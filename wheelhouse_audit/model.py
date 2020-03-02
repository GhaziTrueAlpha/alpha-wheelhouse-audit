from dataclasses import dataclass
import platform
import sys


@dataclass(frozen=True)
class Target:
    impl: str
    major: int
    minor: int
    abi: str
    platforms: tuple


def default_platform() -> str:
    system = platform.system().lower()
    machine = platform.machine().lower()
    if system == "windows":
        return "win_amd64" if machine in ("amd64", "x86_64") else "win32"
    if system == "darwin":
        return "macosx_11_0_arm64" if machine == "arm64" else "macosx_10_9_x86_64"
    return "manylinux_2_17_" + machine


def current_target(python=None, impl="cp", abi=None, platform_name=None) -> Target:
    text = python or (str(sys.version_info.major) + "." + str(sys.version_info.minor))
    try:
        major_text, minor_text = text.split(".", 1)
        major, minor = int(major_text), int(minor_text)
    except ValueError as exc:
        raise ValueError("python version must look like 3.11") from exc
    py_tag = impl + str(major) + str(minor)
    return Target(
        impl=impl,
        major=major,
        minor=minor,
        abi=abi or py_tag,
        platforms=(platform_name or default_platform(),),
    )
