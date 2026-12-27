# Updating Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review an automatic update of an action or package before accepting it

## Prerequisites

[Pinning Actions](../pinning-actions/README.md), and [Installing Dependencies](../../m03/installing-dependencies/README.md) for the lists of packages.

## Concepts

A fixed version does not change alone, and that includes the corrections of security. Someone must look for new versions, change the SHA and the comment, and test. Dependabot, a service of GitHub, does the repetitive part: it opens a pull request for each update. The decision stays with you.

Three settings decide if people read these pull requests or ignore them:

- **`schedule`:** how often it looks. Every week is enough for a small project.
- **`groups`:** several updates in one pull request, instead of one for each.
- **`cooldown`:** how many days a new version waits. A malicious version of a popular package is often discovered in hours, so waiting lets others discover it first. Without this key, [since July 2026](https://github.blog/changelog/2026-07-14-dependabot-version-updates-introduce-default-package-cooldown/) the wait is 3 days. Security updates do not wait.

## Examples

Create `.github/dependabot.yml` on a new branch of your practice repository. It is not a workflow, so it stays outside the folder `workflows`:

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
    groups:
      actions:
        patterns: ["*"]
  - package-ecosystem: pip
    directory: /requirements
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
```

For actions, `/` already means the folder of the workflows. The packages stay without a group, because a new Ruff and a new psycopg deserve separate decisions. The [reference](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) has the other options.

## Expected results

After the merge, Dependabot reads the file and opens a pull request when it finds a version that has waited enough. If you already have the newest ones, nothing appears, and that is correct. This file was only read against the documentation: Dependabot runs only on GitHub.

Review an update in the same order each time:

1. **What changed in the files?** Only versions and hashes should change. For an action, ask the original repository if the SHA belongs to the tag.
2. **What changed in the program?** Read the notes of the version, and compare `action.yml`: new inputs, other defaults, new downloads.
3. **What do the tests say?** They come last, because they do not look at the first two questions.

## Common errors

Joining every update without reading, because the check is green: then the new code of a stranger enters by itself. Leaving twenty pull requests open: group them or look less often. Expecting an alert for an action pinned by SHA: in December 2026, Dependabot [does not create alerts](https://docs.github.com/en/actions/reference/security/secure-use) for those, so the weekly update is what warns you.

## Safety

GitHub treats a pull request of Dependabot [like one from a fork](https://docs.github.com/en/code-security/reference/supply-chain-security/troubleshoot-dependabot/dependabot-on-actions): the token only reads, and the secrets of Actions do not arrive. There is a separate list of secrets for Dependabot. Do not copy a key to it only to turn a check green, because the new version of the package would run with that key.

## Guided activity

Three pull requests wait for your review, and all their checks are green. For each one, decide: accept, refuse or ask for a change. The lines with `-` leave and the ones with `+` enter.

```text
A, from Dependabot: tests.yml
- uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.0.0
+ uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0

B, from a person, "update checkout": tests.yml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
+ uses: actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 # v7.0.2

C, from a person, "update Ruff": requirements/dev.in
- ruff==0.17.7
+ ruff==0.17.8
```

Use these commands, and open the [comparison of setup-python](https://github.com/actions/setup-python/compare/v7.0.0...v7.1.0) to look for its `action.yml`:

```bash
git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"
git ls-remote https://github.com/actions/checkout "refs/tags/v7*" "refs/tags/v6.1*"
```

Compare with the [answer](../answers/README.md#updating-dependencies).

## Summary

Let Dependabot look for versions, with a wait of some days and few groups. You check the origin of the commit, what changed in the program, and only then the color of the tests.

## Navigation

[Guide](../../../README.md) · [Previous: Pinning Actions](../pinning-actions/README.md) · [Next: Short-Lived Credentials](../short-lived-credentials/README.md)
