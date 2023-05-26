from dataclasses import dataclass, field

from .model import Target


@dataclass(frozen=True)
class WheelName:
    filename: str
    distribution: str
    version: str
    build: str
    python_tags: tuple
    abi_tags: tuple
    platform_tags: tuple


@dataclass
class Compatibility:
    compatible: bool
    reasons: list = field(default_factory=list)


def parse_wheel_filename(name: str) -> WheelName:
    base = name[:-4] if name.lower().endswith(".whl") else name
    parts = base.split("-")
    if len(parts) < 5 or not parts[0] or not parts[1]:
        raise ValueError("not a PEP 427 wheel filename")
    return WheelName(
        filename=name,
        distribution=parts[0].replace("_", "-"),
        version=parts[1],
        build="-".join(parts[2:-3]),
        python_tags=(parts[-3],),
        abi_tags=(parts[-2],),
        platform_tags=(parts[-1],),
    )


def _pair_ok(py_tag: str, abi_tag: str, target: Target) -> bool:
    if abi_tag == "none":
        return py_tag in {target.impl + str(target.major) + str(target.minor),
                          "py" + str(target.major) + str(target.minor)}
    if abi_tag == target.abi:
        return py_tag == target.impl + str(target.major) + str(target.minor)
    return False


def assess(parsed: WheelName, target: Target) -> Compatibility:
    reasons = []
    py_ok = any(
        _pair_ok(py, abi, target)
        for py in parsed.python_tags
        for abi in parsed.abi_tags
    )
    if not py_ok:
        reasons.append(
            "python/abi " + ",".join(parsed.python_tags) + "/" + ",".join(parsed.abi_tags)
            + " does not match " + target.impl + str(target.major) + str(target.minor)
            + "/" + target.abi
        )
    platform_ok = any(
        tag == "any" or tag in target.platforms for tag in parsed.platform_tags
    )
    if not platform_ok:
        reasons.append(
            "platform " + ",".join(parsed.platform_tags)
            + " is not in " + ",".join(target.platforms)
        )
    return Compatibility(py_ok and platform_ok, reasons)
