# Wheelhouse Compatibility Auditor

> Release engineers building offline wheelhouses find out too late that a mirrored wheel targets a different Python ABI or platform. This tool scans a wheel directory, parses PEP 427 tags and dist-info metadata, and gives a CI-friendly pass/fail report for an explicit target interpreter.

**Stack:** Python

**Status:** v0.13.0 development checkpoint (2026-08-06)

## Recent checkpoints
- v0.8.0 (2023-06-04): outline Scan wheel directories and assemble tag compatibility reports implementation notes in DEVLOG
- v0.9.0 (2024-09-09): Scan wheel directories and assemble tag compatibility reports
- v0.10.0 (2024-09-16): prepare Read dist-info METADATA and report filename metadata mismatches implementation notes in DEVLOG
- v0.11.0 (2025-01-27): Read dist-info METADATA and report filename metadata mismatches
- v0.12.0 (2026-08-02): Wire CLI flags, text table output, and JSON report payloads
- v0.13.0 (2026-08-06): polish Harden filename parsing for compressed tag sets and isolate unreadable archives implementation...

## Next milestone
- v0.15.0: Harden filename parsing for compressed tag sets and isolate unreadable archives
