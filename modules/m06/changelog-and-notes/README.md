# Changelog and Release Notes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write notes that tell a user what changed, what may break and what to do

## Prerequisites

[One Source for the Version](../one-source-of-version/README.md).

## Concepts

Commits are written for who maintains the code. Notes are written for who uses the program and has five minutes before updating. That person has three questions:

1. What changed for me?
2. What may stop working?
3. What do I have to do, and when?

The changelog is a file in the repository with one section per version, the newest at the top. [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) suggests common titles, such as Added, Changed, Fixed and Security. Stockline adds "What to do" for the third question.

The release notes are the section of one version, shown on the page of the release. Do not write them twice: the pipeline cuts the section from the file. Then the notes were reviewed in the same pull request as the code, and they say the same in both places.

GitHub can also [generate notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes): a list of the merged pull requests and of who contributed. It is a good memory for you, before you write. It does not answer questions 2 and 3.

## Examples

The same change, as a commit and as a note:

```text
commit: refactor(server): wrap quantities in items
note:   May break your client: /stock now answers {"items": {"BOLT-M8": 10}}.
        Before, the quantities were at the first level.
        If you read /stock, read the field items before you update.
```

Now cut the notes of 0.2.0 from the changelog of Stockline, in `stockline-practice`:

```bash
python tools/check_release.py v0.2.0 --notes dist/notes.md
```

## Expected results

The file `dist/notes.md` has only the top section, without its title:

```text
### Added

- Stockline can keep its data in PostgreSQL: put an address that starts with `postgresql://` in `STOCKLINE_DB` and install `requirements/postgres.txt`.

### What to do

- Nothing, if you use SQLite. The file `stockline.db` of version 0.1.0 still works, and no library is needed.
- Stockline does not copy data from SQLite to PostgreSQL. A new database starts empty.
```

"Nothing" is also an answer, and often the one that people look for. The sentence about `stockline.db` was tested: a file written by 0.1.0 was read and changed by 0.2.0. The last line says what the program does not do, before someone discovers it with real data.

## Common errors

Copying the list of commits: the reader has to guess what matters. "Several fixes and improvements": it says that something changed and hides what. Putting the break at the end, after ten small items: it goes first or in bold. Leaving the notes for the day of the release: write each line in the pull request that makes the change, while you remember it.

## Safety

Notes are public. When you fix a vulnerability, say which versions are affected and which one is safe, but not a recipe to exploit it. Never copy a name of a customer, an internal address or a line of a log with data into them.

## Guided activity

These are the commits since 0.2.0, invented for this activity:

```text
feat(server): list movements with GET /movements, newest first
refactor(server): wrap quantities in items
fix(server): answer 503 in /health when the database cannot be read
test: cover the largest movement
ci: cache pip downloads
```

1. Decide the version, and which commits do not belong in the notes.
2. In `stockline-practice`, on a new branch, write the new section at the top of `CHANGELOG.md`, with the date of today in the form `2026-12-27`. Answer the three questions.
3. Predict what `check_release.py` says now with your new tag, and run it with `--notes notes.md`. Change what is missing and run it again.

These changes do not exist in the code, so do not publish them. Finish with `git restore .` and delete `notes.md`. Compare with the [answer](../answers/README.md#changelog-and-release-notes).

## Summary

Write each note in the pull request of its change, for the person who updates: what changed, what may break and what to do. The pipeline copies that section to the release and never writes it for you.

## Navigation

[Guide](../../../README.md) · [Previous: One Source for the Version](../one-source-of-version/README.md) · [Next: A Release from a Tag](../release-from-a-tag/README.md)
