import argparse
import json
import sys

from .audit import audit_wheelhouse
from .model import current_target


def build_parser():
    parser = argparse.ArgumentParser(
        prog="wheelhouse-audit",
        description="Audit wheel files for a target Python environment.",
    )
    parser.add_argument("--wheel-dir", default="dist", help="directory containing .whl files")
    parser.add_argument("--python", help="target Python version, for example 3.11")
    parser.add_argument("--impl", default="cp", help="interpreter tag prefix (default: cp)")
    parser.add_argument("--abi", help="target ABI tag (default: cp<major><minor>)")
    parser.add_argument("--platform", help="target platform tag (default: current platform)")
    parser.add_argument("--json", action="store_true", help="emit a JSON report")
    return parser


def format_text(report) -> str:
    lines = [
        "Target: " + report.target["impl"] + str(report.target["major"])
        + str(report.target["minor"]) + "/" + report.target["abi"]
        + " on " + ",".join(report.target["platforms"]),
        "Wheels: " + str(report.counts["total"]) + " total, "
        + str(report.counts["compatible"]) + " compatible, "
        + str(report.counts["incompatible"]) + " incompatible",
    ]
    for wheel in report.wheels:
        status = "OK" if wheel.compatible else "FAIL"
        label = wheel.distribution + "-" + wheel.version if wheel.distribution else wheel.filename
        lines.append(status + "  " + label + "  (" + wheel.filename + ")")
        for issue in wheel.issues:
            lines.append("      - " + issue)
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        target = current_target(args.python, args.impl, args.abi, args.platform)
    except ValueError as exc:
        parser.error(str(exc))
    try:
        report = audit_wheelhouse(args.wheel_dir, target)
    except NotADirectoryError as exc:
        print("error: " + str(exc), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report.to_dict(), indent=2, sort_keys=True))
    else:
        print(format_text(report))
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
