# Safe execution

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Practice uses fictional data, in the learner's own machine and practice repository. Example workflows live outside `.github/workflows`, so GitHub never starts them in this repository. Every correct example declares minimum permissions and a time limit. A vulnerable example is marked as such in the file and beside its link, never contains a working attack against a third party, and always has its fixed version. No exercise asks for a real credential: secrets are invented values. CI runs only the fixed code tracked in this repository, never learner code, with read-only permission, and leaves no container, network or volume behind.

Changes go through a reviewed ADR, and earlier versions are kept.
