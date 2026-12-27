# Actions, tools and pinned versions

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

The workflows of this repository pin every action by full commit SHA, with the version in a comment. The lessons teach that and the workflow lockfile, and say which one each example uses. Images are pinned by tag and SHA-256 digest, and packages by exact version and hash. The validators and their tests use only the Python standard library. External workflow checkers arrive in Sprint 2 with a fixed version and a verified hash; they complement the guide's own checks and do not replace them. Versions are reviewed before each release, and an update is a focused PR.

Changes go through a reviewed ADR, and earlier versions are kept.
