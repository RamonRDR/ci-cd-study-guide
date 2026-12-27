# Platforms and versions

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

CI verifies Python 3.12 on the GitHub `ubuntu-latest` and `windows-latest` runners. Those labels change version over time, so a result belongs to the date of its run. Linux containers are verified only on Ubuntu. macOS, ARM machines, self-hosted runners and GitHub Enterprise Server are not tested, and the guide says so. Commands are shown for Bash and PowerShell where they differ. GitHub changes its platform often: each lesson that depends on a dated rule cites the official page and the date it was read.

Changes go through a reviewed ADR, and earlier versions are kept.
