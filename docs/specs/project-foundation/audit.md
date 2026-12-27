# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Checked locally on 2026-12-27 on Linux:

- The foundation validator, the curriculum validator and the unit tests pass, with the standard library only.
- Stockline 0.1.0 passes its tests. Its package is identical in two builds, starts, reports its version, records a movement and stops cleanly.
- Every link of the overlap map leads to a file that exists in the published release, in the three languages.

Repository read back on 2026-12-27: public, MIT, `main` at `8e09c19`. The ruleset `main protection` (30489913) is active and requires the four checks in strict mode.

Not verified by this record: Windows and Codex Review. Their evidence belongs to the PR.
