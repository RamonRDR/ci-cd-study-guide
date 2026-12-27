# Changelog

[English](CHANGELOG.md) · [Português](docs/localized/CHANGELOG.pt-BR.md) · [Español](docs/localized/CHANGELOG.es.md)

## 1.0.0

[Release notes](docs/releases/v1.0.0.md)

The first version has the complete curriculum in three languages, Stockline and its pipeline, the practice folders, the projects, the reference, the assessments, the integration contract and the V1 visual identity.

### Development history

- Basic documents, a reproducible sample package and CI on Ubuntu and Windows.
- Sprint 1: foundation documents, ten ADRs, the planned curriculum (12 modules, 96 entries) with its schema and validator, the overlap map and Stockline 0.1.0, which replaces the sample program.
- Sprint 2: M00 with seven lessons and answers, three exercises, the checker for broken workflows, and actionlint and zizmor in CI with fixed versions and verified hashes.
- Sprint 3: M01, M02 and M03 with 24 lessons and answers, 15 exercises, and Stockline 0.2.0, which accepts PostgreSQL and is tested against a disposable container in CI.
- Sprint 4: M04, M05 and M06 with 22 lessons and answers, and 14 exercises. Stockline gains a packaging command, a container image tested in CI, a changelog and a release check. The checker refuses text from outside inside a command, and pull request code in a trusted event.
- Sprint 5: M07 and M08 with 15 lessons and answers, and eight exercises, and M10, the reference with 100 entries in 12 categories. Stockline gains a Compose file and a check after deployment; CI deploys a good and a bad version and rolls back. The checker also reads composite actions and calls to reusable workflows, and refuses inputs (`inputs`) inside a command.
- Sprint 6: eight projects (M09) with solutions, and 36 quizzes, 12 challenges, 24 interview questions and three mock interviews (M11), all with answers. The checker also reads a second workflow and files such as `dependabot.yml`. CI proves the quizzes that a command can answer, and refuses a page that differs from its data.
- Sprint 7: a final review of the whole guide, the integration contract, the handoff page and a reference consumer that refuses changed or unsafe content. A test refuses a vulnerable exercise that is not marked in its file and in its page.
- Sprint 8: the visual identity, with a continuous loop in copper, the final README in three languages, the full curriculum page, and checks that compare them with their data.
- Sprint 9: release notes in three languages, with their numbers compared with the curriculum, and the version in the README. The content did not change.
