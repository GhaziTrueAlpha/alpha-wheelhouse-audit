# Wheelhouse Compatibility Auditor

Release engineers building offline wheelhouses find out too late that a mirrored wheel targets a different Python ABI or platform. This tool scans a wheel directory, parses PEP 427 tags and dist-info metadata, and gives a CI-friendly pass/fail report for an explicit target interpreter.

**Stack:** Python  
**Edition:** Public  
**Maintainer:** Alpha Insiders

## Features
- Matches compressed Python/ABI/platform tag sets including abi3 and pure-Python any wheels
- Reads zip METADATA to flag name/version drift and corrupt or metadata-less archives
- Emits readable text or JSON with deterministic exit codes for release gates

## Quick start
```bash
python -m wheelhouse_audit --wheel-dir dist --python 3.11 --platform win_amd64 [--json]
```

## Project layout
- `CHANGELOG.md`
- `LICENSE`
- `README.md`
- `VERSION`
- `docs/DEVLOG.md`
- `tests/test_audit.py`
- `wheelhouse_audit/__init__.py`
- `wheelhouse_audit/__main__.py`
- `wheelhouse_audit/audit.py`
- `wheelhouse_audit/cli.py`
- `wheelhouse_audit/model.py`
- `wheelhouse_audit/tags.py`

## Versioning
This repository follows a versioned commit timeline: each commit in the history records a concrete milestone, starting from 0.1.0 up to v1.0.0. See `CHANGELOG.md` for the full release timeline.

## License
MIT © 2026 Alpha Insiders
