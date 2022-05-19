from dataclasses import dataclass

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
