# Correcting a Release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Correct a bad release with a new version instead of moving its tag

## Prerequisites

[Repeatable Releases](../repeatable-releases/README.md), with the release v0.2.0 published in your practice repository.

## Concepts

The release is public, and it has an error. The tempting fix is to correct the code, move the tag v0.2.0 to the new commit and replace the file. Now two different programs are called 0.2.0. When a person says "I use 0.2.0 and it fails", nobody knows which one.

A published version is a fact, so correct it by adding another one:

| What is wrong | What to do |
|---|---|
| Only the text of the notes | Edit the notes on the page and in the changelog |
| The program or a file | Publish v0.2.1 by the same pipeline |
| The program causes damage, and the fix takes time | Mark v0.2.0 as bad now, and publish v0.2.1 later |
| A password is inside the package | Change the password first; then the row above |

Marking is better than deleting. If the page disappears, who already uses v0.2.0 finds no warning, and installations that download it stop.

## Examples

To mark v0.2.0, edit the release on its page: put the warning in the title and in the first line of the notes, and select the option of pre-release. A pre-release is never [the "latest" one](https://docs.github.com/en/rest/releases/releases#get-the-latest-release). With `gh`, the title and the option are one command:

```bash
gh release edit v0.2.0 --title "Stockline v0.2.0 (do not use, see v0.2.1)" --prerelease
```

In the changelog, the convention is a word after the date, `## 0.2.0 - 2026-12-27 [YANKED]`. The fix itself is an ordinary change: a pull request with the correction, a test that fails without it, `__version__` 0.2.1 and a new section at the top. After the merge, push the tag v0.2.1.

Then protect the tags, so that nobody moves one in a hurry. In Settings, open Rulesets, choose "New ruleset" and [New tag ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository):

1. Give it a name, make it Active and leave the bypass list empty.
2. In the target tags, add the pattern `v*`.
3. Select the rules that restrict updates and deletions and that block force pushes. Do not restrict creations, or you cannot push v0.2.1.

## Expected results

If you push the tag v0.2.1 and forgot to raise the version, the first step of `release.yml` stops the release. The same command, on a Linux machine:

```text
release stopped: the tag says 0.2.1, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0
```

No release exists yet, but the tag does, and the ruleset does not let you move it. The simplest way out is to fix the version as 0.2.2 and leave v0.2.1 without a release. Numbers are free. The editing of the release and the ruleset were read in the documentation and in the help of `gh` 2.89.0, not tried on GitHub.

## Common errors

Putting other small changes in the correction: whoever is in trouble wants only the fix. Publishing v0.2.1 from a laptop because it is urgent: it is the worst moment to skip the tests. Forgetting to say in v0.2.1 who must update, and what to do with data that the error already changed.

## Safety

Moving a tag is also what an attacker does: the name stays, and the content changes. This is the reason to pin actions by SHA, and now you see it from the side of who publishes. The ruleset stops that for everyone outside the bypass list, and an immutable release also locks the files.

## Guided activity

See what a moved tag does to other people, without GitHub. In a new empty folder, create a local "server" and a repository for the author, publish v0.2.0, and let a colleague clone it:

```bash
git init --bare --initial-branch=main server.git
git clone server.git author
cd author
git commit --allow-empty -m "release 0.2.0"
git tag v0.2.0
git push origin HEAD:main v0.2.0
cd ..
git clone server.git colleague
```

Now the author "corrects" the release by moving the tag:

```bash
cd author
git commit --allow-empty -m "fix 0.2.0"
git tag -f v0.2.0
git push origin HEAD:main
git push --force origin v0.2.0
cd ../colleague
git pull
git log --oneline -1 v0.2.0
git fetch --tags
```

1. Before you run the last three commands, predict: which commit is v0.2.0 for the colleague after `git pull`? Does `git pull` give a warning?
2. What does `git fetch --tags` answer?
3. Which commit does a person receive who clones today?
4. Write the two lines that you would put on the page of v0.2.0 in place of all this.

Compare with the [answer](../answers/README.md#correcting-a-release), and delete the folder.

## Summary

Never change what has a published name. Mark the bad version, publish the next one by the same pipeline, and let a ruleset refuse to move or delete the tags.

## Navigation

[Guide](../../../README.md) · [Previous: Repeatable Releases](../repeatable-releases/README.md)
