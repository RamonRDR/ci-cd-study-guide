# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target: v1.0.0, guide ID `ci-cd-study-guide`, public under the MIT license. After the guide, a learner builds a GitHub Actions pipeline that tests, packages and publishes an API, deploys it with approval and goes back when something is wrong.

## Scope

- **Included:** GitHub Actions, checks, tests in the pipeline, secrets and permissions, artifacts, container images, versions, releases, controlled deployment, rollback and diagnosis.
- **Not included:** GitLab CI, Jenkins, Kubernetes, Terraform, cloud providers, self-hosted runners, macOS and paid services.

## Prerequisites

- **Required:** basic Git, running commands in a terminal and reading simple Python.
- **Recommended from M03:** basic automated tests and SQL. From M05: basic containers.
- **Tools:** Python 3.12 and Git. A free GitHub account to see real runs, and Docker for the container lessons. Each lesson can also be read without installing anything.
- **Cost:** none with a public practice repository. Private repositories have limits, and the guide says which.

## Goals by seniority

These are study goals, not a promise of a job or certification.

- **Junior:** creates a workflow that runs the tests on every pull request, reads the logs and fixes a failure.
- **Mid-level:** builds a pipeline with a database, cache, versioned artifact and release, with minimum permissions.
- **Senior:** designs deployment with approval and rollback, reviews the risks of a pipeline and explains what it does not guarantee.

## Planned curriculum

| ID | Module | Entries |
|---|---|---:|
| M00 | Getting Started | 7 |
| M01 | Workflows | 8 |
| M02 | Data & Flow | 8 |
| M03 | Tests & Quality Gates | 8 |
| M04 | Pipeline Security | 8 |
| M05 | Artifacts & Images | 7 |
| M06 | Versions & Releases | 7 |
| M07 | Deployment & Rollback | 8 |
| M08 | Diagnosis & Maintenance | 7 |
| M09 | Practical Projects | 8 |
| M10 | CI/CD Reference | 12 |
| M11 | Practice & Technical Interviews | 8 |

Total: 96 planned entries (68 lessons, 8 projects, 12 reference categories, 8 assessment chapters). The [manifest](../../../curriculum/manifest.json) says which ones are published.

## Projects

- Junior: First Stockline Pipeline. Run the Stockline tests on every pull request, with minimum permissions and a time limit.
- Junior: Two-System Matrix. Prove that Stockline works on Ubuntu and Windows without repeating the job.
- Junior: Broken Workflow Repair. Find and fix every planted defect in a workflow.
- Mid-level: Pipeline with PostgreSQL. Test the API against a disposable database, with a cache and required checks.
- Mid-level: Versioned Image. Build, test and publish an image that can be traced back to its commit.
- Mid-level: Tagged Release. Publish a release from a tag and stop it when version, notes or files disagree.
- Senior: Controlled Deployment. Deliver one artifact to staging and production with approval, checks and a tested rollback.
- Senior: Pipeline Security Review. Review a vulnerable pipeline by risk and defend the order of the fixes.

Standard profile: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2) and 3 mock interviews (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. That is 75 assessment records plus 8 projects. Languages do not multiply counts, and difficulty is recorded separately from recommended seniority.
