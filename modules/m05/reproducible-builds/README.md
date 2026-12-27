# Reproducible Builds

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Produce the same package from the same source and compare it by checksum

## Prerequisites

[Sharing Artifacts Between Jobs](../sharing-artifacts/README.md), with everything committed in your practice repository.

## Concepts

A build is reproducible when the same source gives the same file, byte by byte, on another day and on another machine. Then a checksum answers a question that is otherwise difficult: did this package really come from this commit? Anyone can build again and compare.

Most tools do not give this for free, because they write into the file things that are not your code. These are the usual ones, and what `tools/package.py` does about each:

| What changes | Why | What the script does |
|---|---|---|
| The date | A zip stores the date of each file | Writes always the same date |
| The order | The system lists a folder in the order that it wants | Sorts the names |
| The line endings | Git on Windows may give files with two characters at the end of each line | Writes always one |
| The compression | Another version of the library may compress in another way | Does not compress |

## Examples

In `stockline-practice`, build twice in two folders, with some seconds between them:

```bash
python tools/package.py one
python tools/package.py two
```

## Expected results

Both lines are equal, and they should also be equal to this one, if your folder `app` is the one of Stockline 0.2.0:

```text
c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
```

We got this number with Python 3.13 on a Linux machine and with Python 3.12 in a job run with act. If yours is different, compare the folder `app` with the one of the guide before you suspect the tool.

## Common errors

Comparing the size: two different files can have the same number of bytes. Building twice at the same moment and calling the result reproducible: the date did not have time to change. Expecting the same from an image: we built the Stockline image twice from the same source, without the cache, and the two identifiers were different, because an image also records dates.

## Safety

Reproducible does not mean safe. If the source has a bad line, every build has the same bad line, with a perfect checksum. What you gain is that nobody can put something in the package without also leaving it in the source, where a review can see it. That is true only if someone does build again and compare.

## Guided activity

Break the script in three ways, one at a time. For each change in `tools/package.py`, predict if the folders `one` and `two` will have the same checksum. Build twice, with three seconds or more between the builds, and undo it with `git restore tools app`:

1. The date. Put `import time` below the other imports, and change the line of `STAMP` to `STAMP = time.localtime()[:6]`.
2. The order. Change `sorted(files)` to `files`.
3. The line endings. Remove from `path.read_bytes()` the part that starts with `.replace(` until the end of the line. Build `one`, then run the command below, which gives a file the line endings of Windows, and build `two`.

```bash
python -c "from pathlib import Path; p = Path('app/stock.py'); p.write_text(p.read_text(encoding='utf-8'), encoding='utf-8', newline='\r\n')"
```

Then answer: a job builds twice on the same machine and compares. Which of the three errors would it find? At the end, delete the folders `one` and `two`, and compare with the [answer](../answers/README.md#reproducible-builds).

## Summary

Take out of the file what is not the source: date, order, line endings and compression. Then the checksum identifies the content, and anyone can repeat the build on another machine to verify it.

## Navigation

[Guide](../../../README.md) · [Previous: Sharing Artifacts Between Jobs](../sharing-artifacts/README.md) · [Next: Building the Image](../building-the-image/README.md)
