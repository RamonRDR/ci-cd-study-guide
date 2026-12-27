# One Source for the Version

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Stop a release when the tag, the code and the changelog disagree

## Prerequisites

[Choosing a Version](../choosing-a-version/README.md), and the practice repository with the ruleset of [Required Checks](../../m03/required-checks/README.md).

## Concepts

The same number appears in several places: the tag, the code, the changelog, the package, the label of the image. If people type it in each one, one day they disagree. Then a file called 0.3.0 answers "0.2.0", and nobody knows what is running.

Give each place a role:

- **One source:** in Stockline, `__version__` in `app/__init__.py`. It changes in a pull request, so someone reviews it.
- **Copies made by a program:** the package contains `app`, so it brings the number with it. The `VERSION` of the image must also be read from the code, never typed.
- **Places that a person writes:** the tag and the changelog. A program cannot invent them, but it can compare them with the source and stop.

Some tools do the opposite and take the number from the tag. That also works. What does not work is having two sources.

## Examples

Stockline has a small program for this, `tools/check_release.py`, and a `CHANGELOG.md`. If your practice repository does not have them, create a branch and copy the project again, with the command of [Tests in the Pipeline](../../m03/tests-in-the-pipeline/README.md). In `stockline-practice`, ask three times:

```bash
python tools/check_release.py v0.2.0
python tools/check_release.py v0.3.0
python tools/check_release.py 0.2.0
```

In a workflow that starts from a tag, the tag comes from GitHub, by `env`:

```yaml
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.ref_name }}
        run: python tools/check_release.py "$TAG"
```

`github.ref_name` is the short name, `v0.2.0`. `github.ref` is the long one, `refs/tags/v0.2.0`, and the program refuses it.

## Expected results

The first command ends with code 0 and the other two with code 1, on a Linux machine:

```text
v0.2.0: the tag, the code and the changelog agree
release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0
release stopped: the tag must be like v0.2.0, found '0.2.0'
```

The message names every place that disagrees. With "version error" alone, the next person would have to open three files.

## Common errors

Letting the pipeline change the number and push a commit: `main` refuses a direct push, and the tested commit is no longer the released one. Checking at the end, after the package exists: do it first, because it takes less than a second. Creating the tag before joining the pull request that raises the number: the check stops it, and you then have a wrong tag to delete.

## Safety

The name of a tag is text that someone chose. Pass it by `env` and inside quotes, never with `${{ }}` in the middle of a command. The program also accepts only one form, a `v` and three numbers.

## Guided activity

A team wrote `practice/m06/one-source-of-version/start/release-check.yml`. For months it was always green, and still the tag v0.3.0 delivered a program that says 0.2.0. In the folder of the guide:

```bash
python practice/check.py m06/one-source-of-version
```

```text
Checking practice/m06/one-source-of-version/start/release-check.yml
problem: on.push.tags: expected ["v*"], found (nothing)
problem: on.push.branches: expected (nothing), found ["main"]
problem: jobs.check.steps.2.env.TAG: expected ${{ github.ref_name }}, found (nothing)
Result: 3 problem(s).
```

1. Where does the start file get its `TAG`, and what is it really comparing?
2. Which disagreement can this file still find?
3. Repair it. Why must the check come before the package?

Compare with the [answer](../answers/README.md#one-source-for-the-version).

## Summary

One place owns the number, programs copy it, and a check compares what people write. A check needs two independent values: if both come from the same file, it is always green.

## Navigation

[Guide](../../../README.md) · [Previous: Choosing a Version](../choosing-a-version/README.md) · [Next: Changelog and Release Notes](../changelog-and-notes/README.md)
