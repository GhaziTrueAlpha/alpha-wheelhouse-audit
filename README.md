# Wheelhouse Compatibility Auditor

> Release engineers building offline wheelhouses find out too late that a mirrored wheel targets a different Python ABI or platform. This tool scans a wheel directory, parses PEP 427 tags and dist-info metadata, and gives a CI-friendly pass/fail report for an explicit target interpreter.

**Stack:** Python

**Status:** v0.6.0 development checkpoint (2022-10-23)

## Recent checkpoints
- v0.1.0 (2020-01-02): Bootstrap wheelhouse-audit package entry, CLI main, and module launcher
- v0.2.0 (2020-01-09): tighten Add target interpreter model and platform default resolution implementation notes in DEVLOG
- v0.3.0 (2020-03-02): Add target interpreter model and platform default resolution
- v0.4.0 (2022-05-19): Parse PEP 427 wheel filenames into structured tag records
- v0.5.0 (2022-10-12): Implement Python and ABI tag compatibility matching reasons
- v0.6.0 (2022-10-23): summarize Add platform tag matching with any-wheel fallback implementation notes in DEVLOG

## Next milestone
- v0.7.0: Add platform tag matching with any-wheel fallback
