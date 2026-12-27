# M06: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Choosing a Version

| Item | After 0.2.0 | After 1.4.2 | Who notices |
|---|---|---|---|
| 1 | 0.3.0 | 1.5.0 | Only who wants the new list |
| 2 | 0.3.0 | 2.0.0 | Who sends large deliveries: a valid request is now refused |
| 3 | 0.3.0 | 2.0.0 | Every script that reads the text |
| 4 | 0.2.1 | 1.4.3 | Who watches the service, and for the better |
| 5 | 0.3.0 | 2.0.0 | Who already uses such a code |
| 6 | 0.2.1 or no release | 1.4.3 or no release | Nobody: Stockline is an API and a command, not a library |

Item 5 looks like a fix. The rule was strange, but it was written, and a client that follows it stops working. Item 6 would be a break in a project that other programs import. The same diff can deserve different numbers, because the contract is different.

[Back to the lesson](../choosing-a-version/README.md)

## One Source for the Version

1. It reads `__version__` from the code and puts a `v` in front. So it compares the code with itself. The real tag never enters, and the workflow does not even start with a tag: it runs on each change of `main`.
2. Between the code and the changelog. If someone raises the number and forgets the notes, it becomes red. That is useful on `main`, but it does not replace the check of the tag.
3. Start with `tags: ["v*"]`, take `TAG` from `github.ref_name` and check before anything is built. If the check comes later, a package with the wrong number already exists, and a later step can publish it by mistake.

With the start file, a tag v0.3.0 on code 0.2.0 gives this, on a Linux machine:

```text
v0.2.0: the tag, the code and the changelog agree
```

The number in the message is not the one that you pushed. The repaired file is [here](../../../practice/m06/one-source-of-version/answer/release-check.yml).

[Back to the lesson](../one-source-of-version/README.md)

## Changelog and Release Notes

The version is 0.3.0, because the change of `/stock` can break a client. The commits `test` and `ci` stay out: nobody who uses Stockline notices them. The `refactor` goes in, and first. Its title says that nothing changed for the user, and that is false. One possible section:

```text
## 0.3.0 - 2027-01-15

### Changed

- **May break your client:** `/stock` now answers `{"items": {"BOLT-M8": 10}}`. Before, the quantities were at the first level.

### Added

- `GET /movements` lists the movements of the stock, newest first.

### Fixed

- `/health` answers 503 when the database cannot be read. Before, the connection closed without an answer.

### What to do

- If you read `/stock`, read the field `items` before you update. Nothing else needs a change.
```

The first time, the program stops and writes no file, because the code still has the old number. After you change `__version__` to `0.3.0`, it accepts:

```text
release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0
v0.3.0: the tag, the code and the changelog agree
```

The program checks that notes exist, not that they are good. "Several improvements" would also pass. Only a person who reads them can see that.

[Back to the lesson](../changelog-and-notes/README.md)

## A Release from a Tag

1. They receive the program with the error. Without `needs`, the two jobs start together, and the release does not wait for the tests. The run becomes red after the page is already public, because there is no `--draft`.
2. A release called v0.3.0 whose program answers 0.2.0. The job `package` finds the disagreement, and nobody waits for it.
3. No. The job `release` builds its own. For Stockline the bytes would be equal, because its build is reproducible. In most projects nobody can promise that, and nothing here compares them.

The permission is also in the wrong place. With `contents: write` at the top, the job that runs the tests can write to the repository, and so can any code that a test calls. The start file also uses `--generate-notes`, so nobody reads what to do before updating. The repaired file is [here](../../../practice/m06/release-from-a-tag/answer/release.yml). The checker reads only the text: it does not prove that the release works or that the workflow is secure.

[Back to the lesson](../release-from-a-tag/README.md)

## Promoting the Same Artifact

Part one. It still runs and says the same version, but it is another file:

```text
stockline 0.2.0
stockline.pyz: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

A version is a name that the file says about itself. The checksum is calculated from the content. To know if two environments run the same thing, compare the second. Run `python tools/package.py` again to have a good package.

Part two. Production does not wait for staging: it needs only `package`, so it starts at the same time and can finish before the failure. It also downloads the code and builds its own file. What staging tried, good or bad, says nothing about that file.

After the repair, production needs both jobs: `staging` for the order, and `package` because a job reads only the outputs of the jobs in its own `needs`. The repaired file is [here](../../../practice/m06/promoting-the-same-artifact/answer/promotion.yml).

[Back to the lesson](../promoting-the-same-artifact/README.md)

## Repeatable Releases

1. Start file: the group `release` is the same for every tag, and `cancel-in-progress: true` cuts the run of v0.2.0. A half draft remains, and nobody sees a failure, only a cancelled run. Repaired: each tag has its own group, and both finish.
2. Start file: it creates a second draft. Then the upload finds one of the two drafts by the name of the tag, and you do not choose which. If it is the old one, it stops, because without `--clobber` a file that already exists is an error. Repaired: it keeps the only draft and sends the two files again.
3. Start file: it tries to create and to send again, for a release that people already use, and never compares anything. Repaired: it compares the checksums and changes nothing. Green means "the page already has exactly these files".

The comparison of case 3 works because the build is reproducible. In a project where each build gives other bytes, it would be red without any real problem, and it would be better to stop with a message. The repaired file is [here](../../../practice/m06/repeatable-releases/answer/release.yml).

[Back to the lesson](../repeatable-releases/README.md)

## Correcting a Release

1. The old one. `git pull` brings the new commit of `main` and says nothing about the tag:

```text
c002bc3 release 0.2.0
```

2. It ends with code 1. Git refuses to replace a tag that already exists:

```text
 ! [rejected]        v0.2.0     -> v0.2.0  (would clobber existing tag)
```

3. The new one, "fix 0.2.0". So two people with "v0.2.0" have different programs, and only one of them had a warning, after asking for the tags. Your commit numbers are different from these.
4. For example: "Do not use this version: it can record a withdrawal twice. Update to v0.2.1; if you used v0.2.0, compare your stock with the physical count." The error is invented. The two lines say what happens, which version is good and what to do with the past.

[Back to the lesson](../correcting-a-release/README.md)
