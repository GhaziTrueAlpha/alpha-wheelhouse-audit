# Wheelhouse Compatibility Auditor

> Release engineers building offline wheelhouses find out too late that a mirrored wheel targets a different Python ABI or platform. This tool scans a wheel directory, parses PEP 427 tags and dist-info metadata, and gives a CI-friendly pass/fail report for an explicit target interpreter.

**Stack:** Python

**Status:** v0.18.0 development checkpoint (2026-11-09)

## Recent checkpoints
- v0.13.0 (2026-08-06): polish Harden filename parsing for compressed tag sets and isolate unreadable archives implementation...
- v0.14.0 (2026-08-12): refine cli.py design notes ahead of v0.15.0
- v0.15.0 (2026-09-21): Harden filename parsing for compressed tag sets and isolate unreadable archives
- v0.16.0 (2026-10-23): Add regression tests for tag parsing, metadata drift, and corrupt wheels
- v0.17.0 (2026-10-27): clarify Add abi3 forward-compatibility matching and targeted tests implementation notes in DEVLOG
- v0.18.0 (2026-11-09): tighten Add abi3 forward-compatibility matching and targeted tests implementation notes in DEVLOG

## Next milestone
- v0.19.0: Add abi3 forward-compatibility matching and targeted tests
