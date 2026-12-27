# Your Practice Repository

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Prepare a public practice repository with fictional data and check its Actions settings

## Prerequisites

[The Stockline Project](../the-stockline-project/README.md), and a [GitHub account](https://github.com/signup). You also need to know how to clone, commit and push.

## Concepts

GitHub Actions is the service of GitHub that runs pipelines. It reads them from the repository, so to practice you need a repository of your own, where you can break things without disturbing anybody.

This guide uses a public one. In December 2026, the standard machines of GitHub are [free for public repositories](https://docs.github.com/en/billing/concepts/product-billing/github-actions), and a private repository has a monthly allowance. Some features of later modules, such as approval before a deployment, need a public repository in the free plan.

Public means that anyone can read the code, the history and the pipeline files, and that any signed-in person can read the logs. That is fine for fictional data, and only for it.

## Examples

On GitHub, [create a repository](https://github.com/new) named `stockline-practice`. Choose Public and add a README. Then, in the folder that contains `ci-cd-study-guide`, clone it with your user name in place of `YOUR-USER`, and copy the project. In Bash:

```bash
git clone https://github.com/YOUR-USER/stockline-practice.git
cp -R ci-cd-study-guide/stockline/app ci-cd-study-guide/stockline/tests ci-cd-study-guide/.gitignore stockline-practice
cd stockline-practice
git status --short
```

In PowerShell, only the copy is different:

```powershell
Copy-Item -Recurse ci-cd-study-guide/stockline/app, ci-cd-study-guide/stockline/tests, ci-cd-study-guide/.gitignore stockline-practice
```

Now open the page of the repository, then Settings, Actions, General, and compare:

| Section | What to look for |
|---|---|
| Actions permissions | Actions is allowed. Turn on "Require actions to be pinned to a full-length commit SHA" |
| Approval for fork pull requests | At least first-time contributors need your approval |
| Workflow permissions | Only read access, and Actions cannot create or approve pull requests |

## Expected results

Before the commit, `git status --short` shows exactly three new items:

```text
?? .gitignore
?? app/
?? tests/
```

In a new personal repository, the last two sections of the table already have these values. The names and the defaults come from the [official page](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository), read in December 2026. This lesson was not tried with a new account.

## Common errors

Copying the whole guide: its own pipelines would come along. Copy only the three items. Working in a fork of the guide: a fork has special rules, and your pull requests could go to the wrong place. Changing the setting to write access because an example fails: the right answer is to give one permission to one job, as you will see later.

## Safety

Each commit carries your name and an e-mail address, and in a public repository everyone can read them. If you do not want to show yours, turn on the [private address of GitHub](https://github.com/settings/emails) and configure Git to use it before the first commit.

## Guided activity

Before you commit, decide what may enter this repository. For each item, write yes or no and why:

1. The folder `tests`.
2. The file `stockline.db` that appeared when you ran the API.
3. A file with a real password, "only until tomorrow".
4. A list of products copied from the company where you work, without prices.

Then make the commit and send it, and open the Actions tab of the repository. Predict first: what will be there?

```bash
git add .gitignore app tests
git commit -m "feat: add Stockline 0.1.0"
git push
```

Compare with the [answer](../answers/README.md#your-practice-repository).

## Summary

A public repository of your own, with fictional data, is the place to practice. Check its Actions settings once: actions pinned by SHA, approval for forks and read access only.

## Navigation

[Guide](../../../README.md) · [Previous: The Stockline Project](../the-stockline-project/README.md) · [Next: Your First Workflow](../first-workflow/README.md)
