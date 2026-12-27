# CI/CD Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

<div align="center">

### Study. Understand. Practice.

<img src="docs/assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, CI/CD Study Guide. Copper continuous loop with an arrow inside cyan code braces and hexagon, with an open book. Study. Understand. Practice." width="100%" />

<p align="center"><strong>Choose your language</strong><br/><sub>Available in 3 languages</sub></p>
<p align="center">
  <a href="README.md"><img src="docs/assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="docs/localized/README.pt-BR.md"><img src="docs/assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="docs/localized/README.es.md"><img src="docs/assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Study. Understand. Practice.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/README.md"><img src="docs/assets/learning-hub/badge-en.svg" alt="Explore Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-python-en.svg" alt="Study Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-git-en.svg" alt="Study Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-sql-en.svg" alt="Study SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-terminal-en.svg" alt="Study Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-http-api-en.svg" alt="Study HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-fastapi-en.svg" alt="Study FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-software-testing-en.svg" alt="Study Software Testing" width="207" height="34" /></a>
  <a href="README.md" title="Current guide"><img src="docs/assets/learning-hub/study-ci-cd-en.svg" alt="Study CI/CD (Current guide)" width="207" height="34" /></a>
  <br/><sub>Current guide: CI/CD</sub>
</p>
<p align="center"><a href="docs/specs/project-foundation/overlap-map.md">What the other guides already teach</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Created and maintained by Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Technology &amp; Continuous Integration</strong></p>
<p align="center">
  <a href=".github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="docs/adr/0010-platform-compatibility.md"><img alt="CI runners Ubuntu · Windows" src="https://img.shields.io/badge/CI%20runners-Ubuntu%20%C2%B7%20Windows-334155" /></a>
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/ci-cd-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Tools &amp; Dependencies</strong></p>
<p align="center">
  <a href="scripts/external_checkers.py"><img alt="actionlint 1.7.12" src="https://img.shields.io/badge/actionlint-1.7.12-176B87" /></a>
  <a href="scripts/external_checkers.py"><img alt="zizmor 1.33.1" src="https://img.shields.io/badge/zizmor-1.33.1-176B87" /></a>
  <a href="scripts/postgres_smoke.py"><img alt="PostgreSQL 17" src="https://img.shields.io/badge/PostgreSQL-17-176B87" /></a>
  <a href="docs/adr/0003-dependency-policy.md"><img alt="Actions full commit SHA" src="https://img.shields.io/badge/Actions-full%20commit%20SHA-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Testing &amp; Execution</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Repository tests 98 PASS" src="https://img.shields.io/badge/Repository%20tests-98%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Exercises 60 PASS" src="https://img.shields.io/badge/Exercises-60%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Pipeline checks 17 PASS" src="https://img.shields.io/badge/Pipeline%20checks-17%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Proved quizzes 13 PASS" src="https://img.shields.io/badge/Proved%20quizzes-13%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentation &amp; Repository Integrity</strong></p>
<p align="center">
  <a href="docs/curriculum.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="docs/learning-hub/handoff.md"><img alt="Integration contract schema 1" src="https://img.shields.io/badge/Integration%20contract-schema%201-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Engineering &amp; Development</strong></p>
<p align="center">
  <a href="projects/first-stockline-pipeline/README.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-9A4F1B" /></a>
  <a href="reference/README.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-9A4F1B" /></a>
  <a href="docs/specs/project-foundation/specification.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-9A4F1B" /></a>
</p>

<sub>Verified snapshot: <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184">GitHub Actions run 52178405184</a>, main 0a7aa00, tree d21aa812, 2026-12-27 UTC. The numbers are from that run on Ubuntu, not live. On Windows, the checks with containers do not run. The groups are different: do not add them.</sub>
<!-- technical-badges:end -->

</div>

A free, independent guide to CI/CD with GitHub Actions for backend developers, in English, Portuguese and Spanish. You learn to run tests on every change, protect secrets and permissions, build and publish a versioned artifact, deploy it with approval and go back when something is wrong. Practice uses Stockline, a small fictional stock API that also runs on your own machine.

**Status:** in development. The 12 modules are published, and version 1.0.0 is not released yet.

## How to study

Start with M00 and follow the order of the table below. The [full curriculum](docs/curriculum.md) lists every entry. Read the lesson, study its workflow, do the activity in the `start` folder, and only then open the answers of the module. In most exercises, you repair a workflow file, and a [checker](practice/check.py) says what is still wrong. It only reads the file: nothing runs on your machine or on GitHub.

After the lessons, use M09 for the projects, M10 to look things up, and M11 for quizzes, challenges and mock interviews.

## Prerequisites

You need to use a terminal, to commit and push with Git, and to read simple Python. To do the exercises, you need Git and Python 3.12. To see real runs, you also need a free GitHub account and a [practice repository](modules/m00/practice-repository/README.md). The lessons with containers use Docker. No paid service is needed, and the data is fictional. You can read every lesson without an account.

CI checks the examples on Ubuntu and Windows, and runs the containers only on Ubuntu. macOS was not tested. Each lesson says how its example was checked, and what was not seen running on GitHub.

## Learning roadmap

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Module</th><th scope="col">First entry</th><th scope="col">Entries</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Getting Started</td><td><a href="modules/m00/why-automate/README.md">Why Automate</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Workflows</td><td><a href="modules/m01/anatomy-of-a-workflow/README.md">Anatomy of a Workflow</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Data &amp; Flow</td><td><a href="modules/m02/variables-and-contexts/README.md">Variables and Contexts</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Tests &amp; Quality Gates</td><td><a href="modules/m03/tests-in-the-pipeline/README.md">Tests in the Pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Pipeline Security</td><td><a href="modules/m04/what-a-pipeline-can-reach/README.md">What a Pipeline Can Reach</a></td><td align="right">8</td></tr>
  <tr><td>M05</td><td>Artifacts &amp; Images</td><td><a href="modules/m05/what-to-keep/README.md">What to Keep from a Run</a></td><td align="right">7</td></tr>
  <tr><td>M06</td><td>Versions &amp; Releases</td><td><a href="modules/m06/choosing-a-version/README.md">Choosing a Version</a></td><td align="right">7</td></tr>
  <tr><td>M07</td><td>Deployment &amp; Rollback</td><td><a href="modules/m07/what-a-deployment-changes/README.md">What a Deployment Changes</a></td><td align="right">8</td></tr>
  <tr><td>M08</td><td>Diagnosis &amp; Maintenance</td><td><a href="modules/m08/reading-a-failed-run/README.md">Reading a Failed Run</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Practical Projects</td><td><a href="projects/first-stockline-pipeline/README.md">First Stockline Pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>CI/CD Reference</td><td><a href="reference/workflow-triggers/README.md">Workflow Triggers</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Practice &amp; Technical Interviews</td><td><a href="quizzes/junior/README.md">Junior Quiz</a></td><td align="right">8</td></tr>
</tbody>
</table>

Modules: 12 · Entries: 96 · Projects: 8 · Quizzes: 36 · Challenges: 12 · Interview questions: 24 · Mock interviews: 3

## Practice and interviews

- **Projects:** [First Stockline Pipeline](projects/first-stockline-pipeline/README.md) is the first of eight, each with a rubric and a separate solution.
- **Quizzes:** [Junior](quizzes/junior/README.md) · [Mid-level](quizzes/mid/README.md) · [Senior](quizzes/senior/README.md)
- **Challenges:** [twelve broken workflows to repair](challenges/README.md), with a checker.
- **Interviews:** [technical questions](interviews/questions/README.md) and mock interviews: [Junior](interviews/mocks/junior/README.md) · [Mid-level](interviews/mocks/mid/README.md) · [Senior](interviews/mocks/senior/README.md)

The levels are study goals, not a promise of a job or a certification.

## Visual identity

The [V1 visual identity](docs/assets/learning-hub/README.md) has the mark, the credits and the downloads.

## More about the guide

- [Roadmap](docs/roadmap.md)
- [Handoff to Learning Hub](docs/learning-hub/handoff.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [What the other guides already teach](docs/specs/project-foundation/overlap-map.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)

Ramon Rodriguez maintains this independent project. GitHub Actions is a product of GitHub, Inc., which is not affiliated with this project and does not endorse it.
