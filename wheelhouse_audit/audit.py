from dataclasses import asdict, dataclass, field

from email.parser import Parser
from pathlib import Path
import re
import zipfile

from .model import Target
from .tags import assess, parse_wheel_filename


def _normalize_name(value: str) -> str:
    return re.sub(r"[-_.]+", "-", value).lower()


def _read_metadata(path: Path):
    try:
        with zipfile.ZipFile(path) as archive:
            names = [
                name for name in archive.namelist()
                if name.endswith(".dist-info/METADATA") and name.count("/") == 1
            ]
            if not names:
                return "", "", "missing dist-info/METADATA"
            raw = archive.read(sorted(names)[0]).decode("utf-8", "replace")
    except (zipfile.BadZipFile, OSError) as exc:
        return "", "", "unreadable archive: " + str(exc)
    headers = Parser().parsestr(raw, headersonly=True)
    return (headers.get("Name") or "").strip(), (headers.get("Version") or "").strip(), ""


@dataclass
class WheelResult:
    filename: str
    distribution: str
    version: str
    tag_compatible: bool
    compatible: bool
    issues: list = field(default_factory=list)
    metadata_name: str = ""
    metadata_version: str = ""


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
        meta_name, meta_version, meta_error = _read_metadata(path)
        issues = list(compat.reasons)
        if meta_error:
            issues.append(meta_error)
        else:
            if _normalize_name(meta_name) != _normalize_name(parsed.distribution):
                issues.append("metadata name mismatch: " + meta_name + " vs " + parsed.distribution)
            if meta_version != parsed.version:
                issues.append("metadata version mismatch: " + meta_version + " vs " + parsed.version)
        report.wheels.append(WheelResult(
            filename=path.name,
            distribution=parsed.distribution,
            version=parsed.version,
            tag_compatible=compat.compatible,
            compatible=compat.compatible and not issues,
            issues=issues,
            metadata_name=meta_name,
            metadata_version=meta_version,
        ))
    return report
