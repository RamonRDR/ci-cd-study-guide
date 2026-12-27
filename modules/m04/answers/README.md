# M04: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## What a Pipeline Can Reach

1. The packages changed. The code runs in `lint`, with a token that only reads a repository that is already public. The damage is limited by `contents: read` and by `requirements/dev.txt`: with fixed versions and hashes, the new version does not enter until you accept it.
2. The code and the tests changed. The test finds nothing of value: there are no secrets, and the database password in the file is invented. The approval for people who contribute for the first time gives you the chance to read the change before it runs.
3. The workflow file is the part to fear. With write access, the person can send a branch with a new workflow that asks for more permissions and for any secret of the repository. The ruleset protects `main`, but not the other branches. A second login factor and few people with write access limit this one.
4. The actions changed, but not yours: you use the full commit. In a workflow with `@v7`, the new code would run at the next push.

All become worse with a job that publishes, but mainly the third. Today the attacker reaches one repository; on that day, everyone who installs the package. Situations 1 and 4 also grow if the package is built in the same job that runs the tools. That is the reason to separate the jobs.

[Back to the lesson](../what-a-pipeline-can-reach/README.md)

## Token Permissions

Part one.

1. It reads the code, by the general list.
2. It writes packages and nothing else. It lost `contents: read`, because its list replaces the general one. If it needs both, write both.
3. Nothing. It can still run commands, but not use the token to read or write.

Part two. The general list has `issues: write`, but the job `report` has its own list, with only `contents: read`. That list replaces the other, and `gh issue create` receives the 403. Meanwhile `test`, which runs the code of the project, can change the repository, the issues and the packages. The power is in the wrong job.

The [repaired file](../../../practice/m04/token-permissions/answer/weekly.yml) has `contents: read` at the top and `issues: write` only in `report`. To see it on GitHub, bring it to `main` by a pull request. Then plant an error on a branch and use "Run workflow" on that branch. Close the issue at the end. Passing the checker does not prove that a workflow is secure.

[Back to the lesson](../token-permissions/README.md)

## Secrets

1. All four, because the `env` is at the level of the workflow: checkout, setup-python, the tests and the last one. Only the last one needs it. The tests are the worst case, since any line of the project can read the variable.
2. The second, which writes it backwards. The first shows `***`, but it has another problem: the value is written into the script before the shell reads it. A `"` or a `$` inside the secret would change the command. The next lesson is about that.
3. Red, with the message that the secret does not exist. Without the `if`, the run would be green with an empty key.
4. Green, with "The key arrived". Delete the secret when you finish, since nothing uses it.

The repaired file is [here](../../../practice/m04/secrets/answer/warehouse.yml).

[Back to the lesson](../secrets/README.md)

## Script Injection

1. The shell receives this:

```bash
echo "anything"; echo "fix: ok" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

These are two commands. The first prints `anything`, and `grep` looks only at `fix: ok`. The exit code is 0 and the check is green, so the author of the pull request decided the result of your check. Here the damage is a wrong title. With other text it could be any command.

2. The check fails with code 1, because the whole title starts with `anything`. Both results were seen by running the two lines in Bash. In the [repaired file](../../../practice/m04/script-injection/answer/title.yml), the permissions are `{}`: the job reads the title from the event and needs neither the code nor the token. Passing the checker does not prove that a workflow is secure.

3. `github.head_ref`, the string and the commit message are text that a person writes, so they need it. `github.sha` has only digits and letters from `a` to `f`, and a choice comes from your own list. Passing these two by `env` as well costs nothing, and then nobody has to remember the exceptions.

[Back to the lesson](../script-injection/README.md)

## Pull Requests from Forks

1. The trusted event, the code of the pull request, and something valuable in the job: the key and a token that writes. Without the event, a fork receives neither. Without the code of the pull request, the tests are your own. Without the key and with `contents: read`, there is little to take, but the event still gives access that nobody needs. So remove all three.
2. By the documentation, no: since December 2, 2026, the default policy blocks this event in public repositories. It is not a reason to keep it. A policy can change, a private repository does not have this block, and someone may copy the file.
3. After the merge, in a workflow with `push` on `main`: by then a person has read and accepted the code. For the pull request, use a test with a false service. The [repaired file](../../../practice/m04/pull-requests-from-forks/answer/tests.yml) has no key. Passing the checker does not prove that a workflow is secure.

[Back to the lesson](../pull-requests-from-forks/README.md)

## Pinning Actions

1. The comment says `v7.1.0`, but the SHA `5fda3b95...` belongs to `v7.0.0`. Both are real versions, so nothing fails, and the reader believes that the project is updated. The SHA decides; the comment only informs. The command is `git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"`.
2. The repaired file is [here](../../../practice/m04/pinning-actions/answer/tests.yml). It was run with act, and the 9 tests passed in both jobs. Keep the tag beside the digest: the digest decides, and the tag tells people what it is.
3. Inside, that version calls `actions/upload-artifact@v4`, a tag that can move. The answer has two options: use version 5.0.1, whose author wrote a SHA there, or adopt the lockfile, which records both commits.

Passing the checker does not prove that a workflow is secure.

[Back to the lesson](../pinning-actions/README.md)

## Updating Dependencies

The commands gave this on December 27, 2026:

```text
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7
5fda3b95a4ea91299a34e894583c3862153e4b97	refs/tags/v7.0.0
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7.1.0
```

```text
d23441a48e516b6c34aea4fa41551a30e30af803	refs/tags/v6.1.0
3d3c42e5aac5ba805825da76410c181273ba90b1	refs/tags/v7
9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0	refs/tags/v7.0.0
3d3c42e5aac5ba805825da76410c181273ba90b1	refs/tags/v7.0.1
```

- **A: accept.** The SHA belongs to `v7.1.0`. In `action.yml` there are two new inputs, `mirror` and `mirror-token`, to download Python from another address. The default address is the usual one, and you use neither input.
- **B: refuse.** The tag `v7.0.2` does not exist, and the SHA is the one of `v6.1.0`. The "update" goes back to an older major version, and the comment hides it. It may be an accident; the answer is the same. The tests are green because the old version also brings the code.
- **C: ask for a change.** Only the short list changed. The pipeline installs from `requirements/dev.txt`, which still has 0.17.7, so the green check tested the old version. Ask the person to generate the long file again, with the command of the previous module.

In none of the three did the color help. If a pull request of Dependabot itself changes only one of the two lists, do the same as in C.

[Back to the lesson](../updating-dependencies/README.md)

## Short-Lived Credentials

Part one. A small Python script with the same rule of `*` gave these results:

```text
A [3]
B [1, 2, 3]
C [1, 4]
```

- **A** is the choice for production. It accepts only a job that declared the environment `production`, after the rules of that environment.
- **B** accepts any job of the repository, also the one that runs in a pull request with code that nobody reviewed.
- **C** is the worst. Job 4 belongs to another person, who only needs a branch called `main`. The condition checks the branch and forgets whose it is.

Part two. By the documentation, the first run gives `sub` with your user, the repository, their numbers and `ref:refs/heads/main`. On the other branch only the end changes, to `ref:refs/heads/try-identity`. A condition for `main` would refuse that second run.

What this lesson cannot show is the exchange for a real access, because it needs an account in a cloud. Delete `identity.yml` when you finish: a workflow that nobody uses is one more thing to protect.

[Back to the lesson](../short-lived-credentials/README.md)
