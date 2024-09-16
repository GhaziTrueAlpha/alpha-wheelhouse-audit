# Wheelhouse Compatibility Auditor

> Release engineers building offline wheelhouses find out too late that a mirrored wheel targets a different Python ABI or platform. This tool scans a wheel directory, parses PEP 427 tags and dist-info metadata, and gives a CI-friendly pass/fail report for an explicit target interpreter.

**Stack:** Python

**Status:** v0.10.0 development checkpoint (2024-09-16)

## Recent checkpoints
- v0.5.0 (2022-10-12): Implement Python and ABI tag compatibility matching reasons
- v0.6.0 (2022-10-23): summarize Add platform tag matching with any-wheel fallback implementation notes in DEVLOG
- v0.7.0 (2023-05-26): Add platform tag matching with any-wheel fallback
- v0.8.0 (2023-06-04): outline Scan wheel directories and assemble tag compatibility reports implementation notes in DEVLOG
- v0.9.0 (2024-09-09): Scan wheel directories and assemble tag compatibility reports
- v0.10.0 (2024-09-16): prepare Read dist-info METADATA and report filename metadata mismatches implementation notes in DEVLOG

## Next milestone
- v0.11.0: Read dist-info METADATA and report filename metadata mismatches
