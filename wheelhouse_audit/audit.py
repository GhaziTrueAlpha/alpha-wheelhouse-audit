from dataclasses import asdict, dataclass, field
from pathlib import Path

from .model import Target
from .tags import assess, parse_wheel_filename


@dataclass
class WheelResult:
    filename: str
    distribution: str
    version: str
    tag_compatible: bool
    compatible: bool
    issues: list = field(default_factory=list)


@dataclass
class AuditReport:
    target: dict
    wheels: list = field(default_factory=list)

    @property
    def counts(self):
        result = {"total": len(self.wheels), "compatible": 0, "incompatible": 0}
        for wheel in self.wheels:
            result["compatible" if wheel.compatible else "incompatible"] += 1
        return result

    @property
    def ok(self) -> bool:
        return all(wheel.compatible for wheel in self.wheels)

    def to_dict(self) -> dict:
        return {
            "target": self.target,
            "counts": self.counts,
            "wheels": [asdict(wheel) for wheel in self.wheels],
        }


def audit_wheelhouse(directory, target: Target) -> AuditReport:
    root = Path(directory)
    if not root.is_dir():
        raise NotADirectoryError("not a wheel directory: " + str(root))
    report = AuditReport(target=asdict(target))
    for path in sorted(root.glob("*.whl")):
        try:
            parsed = parse_wheel_filename(path.name)
        except ValueError as exc:
            report.wheels.append(WheelResult(
                filename=path.name, distribution="", version="", tag_compatible=False,
                compatible=False, issues=["invalid filename: " + str(exc)],
            ))
            continue
        compat = assess(parsed, target)
        report.wheels.append(WheelResult(
            filename=path.name,
            distribution=parsed.distribution,
            version=parsed.version,
            tag_compatible=compat.compatible,
            compatible=compat.compatible,
            issues=list(compat.reasons),
        ))
    return report
