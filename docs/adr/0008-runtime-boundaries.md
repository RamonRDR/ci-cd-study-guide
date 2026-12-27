# Execution boundaries

[English](0008-runtime-boundaries.md) · [Português](0008-runtime-boundaries.pt-BR.md) · [Español](0008-runtime-boundaries.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Every lesson can be read without an account and shows its commands and results as text. Practice has two places: the learner's machine, and a public practice repository in a free GitHub account. A local run does not imitate token permissions, environment approval, attestations or the workflow lockfile. For that reason each lesson states how its example was checked: run on GitHub, run locally or only analyzed.

Deployments go to a disposable container inside the job, and then to the learner's machine. The guide never calls that a production server. GitLab CI, Jenkins, Kubernetes, Terraform, cloud providers, self-hosted runners and paid services are out of scope. There is no simulator, hosted execution, AI grader or AI interviewer.

Changes go through a reviewed ADR, and earlier versions are kept.
