# Wheelhouse Compatibility Auditor

> Release engineers building offline wheelhouses find out too late that a mirrored wheel targets a different Python ABI or platform. This tool scans a wheel directory, parses PEP 427 tags and dist-info metadata, and gives a CI-friendly pass/fail report for an explicit target interpreter.

**Stack:** Python

**Status:** v0.2.0 development checkpoint (2020-01-09)

## Recent checkpoints
- v0.1.0 (2020-01-02): Bootstrap wheelhouse-audit package entry, CLI main, and module launcher
- v0.2.0 (2020-01-09): tighten Add target interpreter model and platform default resolution implementation notes in DEVLOG

## Next milestone
- v0.3.0: Add target interpreter model and platform default resolution
