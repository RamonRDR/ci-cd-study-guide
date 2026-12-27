# Pipeline Security Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Review a vulnerable pipeline by risk and defend the order of the fixes.

**Level:** Senior · **Time:** 4-6 hours · **Before:** [Short-Lived Credentials](../../modules/m04/short-lived-credentials/README.md), [Keeping a Pipeline Alive](../../modules/m08/keeping-a-pipeline-alive/README.md)

## Context

Another shop wants to join the project, and first it asks for a review of its workflow. The file delivers a package to a warehouse, an invented service that keeps the packages of all the shops. It has been green for a year. The owner says: "It works, so just tell me that it is safe."

It is not safe, and a list of 20 complaints will not help the owner. You must say what can happen, who can do it, and what to repair first. Then you write the file that you would accept.

## Requirements

1. A written review of one or two pages. Each finding has five parts: the lines, what a person could reach, who that person is, how likely it is, and the cost of the repair. It is ordered by what to do first.
2. The review describes the reach and never a working attack. It also says what is already good and what you could not verify.
3. A new `delivery.yml` with three jobs, one after the other: `tests`, `package` and `send`. A pull request runs only the first.
4. `package` has four steps: checkout, Python, build, and an artifact with only the folder `dist`. `send` has three: bring the artifact, compare its checksum, send.
5. Only the last step of `send` sees the key. The job has no permission for the repository and uses the environment `warehouse`.

## Start

Start with [delivery.yml](../../practice/m09/pipeline-security-review/start/delivery.yml), and only read it. It is vulnerable on purpose: never put it in a repository, not even a private one. The new file also stays on your computer, because `warehouse.example` does not exist. The review can go in the documents of your practice repository, with the name `docs/delivery-review.md`.

Work in this order. First write the review with the file alone. Then run zizmor and actionlint and compare: what did they find that you did not, and what did only you find? Last, write the new file and run the checker. If you start with the tools, you will write their list and not yours.

The warehouse accepts the key in a header, and this is the whole command that its owners give. With `--header @-`, curl reads the header from its input, so the key is not in the address nor in the list of programs of the machine:

```bash
printf 'Authorization: Bearer %s' "$WAREHOUSE_KEY" | curl -sS -f --header @- --upload-file dist/stockline.pyz https://warehouse.example/packages/stockline.pyz
```

## What the checker sees

```bash
python practice/check.py m09/pipeline-security-review
```

It reads only the workflow: events, permissions, versions, dependencies, where the key appears and what enters the artifact. The start gives 18 problems. Several of them have the same cause, so the number is not a measure of the danger.

Nobody but a person can judge the review, and the rubric is for that. The checker does not see the settings of the environment, or if the old key was replaced. Passing it does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Reach | "This is bad practice" | Says what can be read or changed, and by whom | Joins two findings that are worse together |
| Order | The order of the lines or of the tool | By damage and chance, with the reason | Has something the owner can do in the next ten minutes |
| Honesty | Says "safe" or "everything is broken" | Separates what was seen from what was supposed | Names what the tools did not find and what you missed |
| New file | Repairs each line and keeps the design | The key lives in one step of one job | Explains why each job has what it has, and nothing else |
| Tone | Blames the author | Short and kind, for someone with little time | The owner can decide without a meeting |

## Extensions

1. The owner asks: "Did somebody use the key?" What can you look at, and what can you not know?
2. The team misses the comments that started a record. How do you give that back without the danger?
3. What would you ask of the warehouse, so that no key has to exist for months?

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: Controlled Deployment](../controlled-deployment/README.md)
