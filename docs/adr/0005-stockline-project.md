# The Stockline project

[English](0005-stockline-project.md) · [Português](0005-stockline-project.pt-BR.md) · [Español](0005-stockline-project.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Every module uses Stockline, a fictional stock API written for this guide. The application stays small on purpose, because what grows is its pipeline. Version 0.1.0 uses only the Python standard library and SQLite, and reports its own version, so that a deployment can prove what is running. PostgreSQL arrives in M03 and the container image in M05. Stockline records movements and refuses to go below zero; it does not copy the inventory projects of the other guides.

Changes go through a reviewed ADR, and earlier versions are kept.
