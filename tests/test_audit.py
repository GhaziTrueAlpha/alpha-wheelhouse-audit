import io
import tempfile
import unittest
import zipfile
from pathlib import Path

from contextlib import redirect_stderr, redirect_stdout
from wheelhouse_audit.audit import audit_wheelhouse
from wheelhouse_audit.cli import main
from wheelhouse_audit.model import Target
from wheelhouse_audit.tags import assess, parse_wheel_filename

TARGET = Target("cp", 3, 11, "cp311", ("win_amd64",))


def make_wheel(folder, filename, name="demo", version="1.0.0", metadata=True):
    path = Path(folder) / filename
    with zipfile.ZipFile(path, "w") as archive:
        if metadata:
            dist = name.replace("-", "_") + "-" + version + ".dist-info"
            archive.writestr(
                dist + "/METADATA",
                "Metadata-Version: 2.1\nName: " + name + "\nVersion: " + version + "\n",
            )
    return path


class TagTests(unittest.TestCase):
    def test_parses_compressed_python_tags_and_build_metadata(self):
        parsed = parse_wheel_filename("demo-1.0.0-1-py2.py3-none-any.whl")
        self.assertEqual(parsed.distribution, "demo")
        self.assertEqual(parsed.version, "1.0.0")
        self.assertEqual(parsed.build, "1")
        self.assertEqual(parsed.python_tags, ("py2", "py3"))
        self.assertEqual(parsed.abi_tags, ("none",))
        self.assertEqual(parsed.platform_tags, ("any",))
        with self.assertRaises(ValueError):
            parse_wheel_filename("demo-1.0.0-py3-none-.whl")

    def test_abi3_is_forward_compatible_within_python_major(self):
        wheel = parse_wheel_filename("demo-1.0.0-cp38-abi3-win_amd64.whl")
        self.assertTrue(assess(wheel, TARGET).compatible)
        newer = parse_wheel_filename("demo-1.0.0-cp312-abi3-win_amd64.whl")
        self.assertFalse(assess(newer, TARGET).compatible)
        older_target = Target("cp", 3, 7, "cp37", ("win_amd64",))
        self.assertFalse(assess(wheel, older_target).compatible)

    def test_rejects_platform_and_python_mismatch(self):
        linux = parse_wheel_filename("demo-1.0.0-cp311-cp311-manylinux_2_17_x86_64.whl")
        result = assess(linux, TARGET)
        self.assertFalse(result.compatible)
        self.assertTrue(any("platform" in reason for reason in result.reasons))


class AuditTests(unittest.TestCase):
    def test_scans_compatible_and_incompatible_wheels(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_wheel(tmp, "demo-1.0.0-cp311-cp311-win_amd64.whl")
            make_wheel(tmp, "old-2.0.0-cp312-cp312-win_amd64.whl", name="old", version="2.0.0")
            report = audit_wheelhouse(tmp, TARGET)
            self.assertEqual(report.counts, {"total": 2, "compatible": 1, "incompatible": 1})
            self.assertFalse(report.wheels[1].tag_compatible)

    def test_flags_metadata_mismatches_and_archive_problems(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_wheel(tmp, "demo-1.0.0-py2.py3-none-any.whl", name="other", version="9.9.9")
            make_wheel(tmp, "empty-1.0.0-py3-none-any.whl", name="empty", version="1.0.0", metadata=False)
            (Path(tmp) / "broken-1.0.0-py3-none-any.whl").write_text("not a zip", encoding="utf-8")
            report = audit_wheelhouse(tmp, TARGET)
            issues = {wheel.filename: wheel.issues for wheel in report.wheels}
            self.assertTrue(any("name mismatch" in item for item in issues["demo-1.0.0-py2.py3-none-any.whl"]))
            self.assertIn("missing dist-info/METADATA", issues["empty-1.0.0-py3-none-any.whl"])
            self.assertTrue(any("unreadable archive" in item for item in issues["broken-1.0.0-py3-none-any.whl"]))


    def test_cli_json_exit_codes_and_missing_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_wheel(tmp, "demo-1.0.0-cp311-cp311-win_amd64.whl")
            out = io.StringIO()
            with redirect_stdout(out):
                code = main(["--wheel-dir", tmp, "--python", "3.11", "--platform", "win_amd64", "--json"])
            self.assertEqual(code, 0)
            self.assertIn('"compatible": 1', out.getvalue())
            make_wheel(tmp, "bad-1.0.0-cp312-cp312-win_amd64.whl", name="bad", version="1.0.0")
            out = io.StringIO()
            with redirect_stdout(out):
                code = main(["--wheel-dir", tmp, "--python", "3.11", "--platform", "win_amd64"])
            self.assertEqual(code, 1)
            self.assertIn("FAIL", out.getvalue())
        err = io.StringIO()
        with redirect_stderr(err):
            code = main(["--wheel-dir", "does-not-exist-wheels", "--python", "3.11"])
        self.assertEqual(code, 2)
        self.assertIn("not a wheel directory", err.getvalue())


if __name__ == "__main__":
    unittest.main()
