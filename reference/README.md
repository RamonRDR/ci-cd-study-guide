# CI/CD Reference

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

- [Workflow Triggers](workflow-triggers/README.md): Events that start a workflow, and the filters that limit them.
- [Workflow and Job Keys](workflow-and-job-keys/README.md): Keys at the level of the workflow and of the job, from the name of a check to the machine that runs it.
- [Step Keys](step-keys/README.md): Keys of one step: what it runs, where, with which values and when.
- [Contexts](contexts/README.md): Groups of values that GitHub Actions knows about the run and that you read with `${{ }}`.
- [Expressions and Functions](expressions-and-functions/README.md): How to compare values, and the functions that decide if a step or job runs.
- [Environment Files and Commands](environment-files-and-commands/README.md): Files, variables and special lines that a step uses to talk to GitHub.
- [Permissions](permissions/README.md): What the token of a job can do. Start with `contents: read` and add one scope in the one job that uses it.
- [Common Actions](common-actions/README.md): The actions that this guide uses, each one with its commit, its main inputs and its limit.
- [Artifacts, Cache and Packages](artifacts-cache-and-packages/README.md): How to keep files, prove that they did not change, and publish and find an image.
- [Environments and Deployments](environments-and-deployments/README.md): The environment of a job and the rules that decide who and what reaches it.
- [Actions on the Command Line](actions-command-line/README.md): Commands of `gh`, the command line of GitHub, to start, read and publish from your terminal or from a job.
- [Common Errors](common-errors/README.md): Messages that you will meet, what causes them and what to write instead.

[Guide](../README.md)
