# Validation contract

Use package EditMode/NUnit tests for deterministic, isolated contracts in the Framework owner; QAFramework for real public Framework runtime certification and lifecycle; planet-devourer or the target game for consumer integration smoke/manual Play Mode. Choose by artifact owner and verification intent, regardless of the entry workspace. Respect existing `.agents/skills/qa-certification-*` in QAFramework when working there.

Don't claim tested because code was generated. Track separately:
- Implemented: code/assets exist.
- Tests authored: executable assertions exist.
- Tests executed: actual execution log/results.
- Integrated: composed in consumer project.
- Validated: observed behavior verified with evidence.

A static package check or `git diff --check` is not a Unity compilation or Play Mode test. If Unity isn't accessible, give precise manual steps and state `Unity executed: NO`. For a missing public API, report boundary/owner and suggest ADR before patching packages.
