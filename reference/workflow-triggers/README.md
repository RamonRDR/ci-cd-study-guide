# Workflow Triggers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Events that start a workflow, and the filters that limit them.

## push

Starts the workflow when a branch or a tag receives commits.

**Syntax**

```yaml
on:
  push:
    branches: [BRANCH]
```

**Example**

```yaml
on:
  push:
    branches: [main]
```

**Caution:** Without a filter, it runs for every branch and tag. The workflow file must also be in the commit that you push.

**Learn:** [Events and Filters](../../modules/m01/events-and-filters/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push)

## pull_request

Starts the workflow when a pull request is opened, reopened or receives commits.

**Syntax**

```yaml
on:
  pull_request:
    branches: [BRANCH]
```

**Example**

```yaml
on:
  pull_request:
    branches: [main]
```

**Caution:** The run uses the merge commit of the pull request, not only your last commit. With a merge conflict, nothing starts.

**Learn:** [Events and Filters](../../modules/m01/events-and-filters/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

## pull_request_target

Starts the workflow of the default branch for a pull request, with access to the repository. It exists to label or comment on a contribution.

**Syntax**

```yaml
on:
  pull_request_target:
    types: [ACTIVITY]
```

**Example**

```yaml
on:
  pull_request_target:
    types: [opened]
```

**Caution:** Never download or run the code of the pull request in this event: a stranger's code would run with your secrets. To test it, use `pull_request`. Since December 2, 2026, public repositories block this event unless a policy allows it.

**Learn:** [Pull Requests from Forks](../../modules/m04/pull-requests-from-forks/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target)

## workflow_dispatch

Adds the button "Run workflow", so a person can start the workflow by hand and fill in inputs.

**Syntax**

```yaml
on:
  workflow_dispatch:
    inputs:
      NAME:
        type: choice
        options: [VALUE, VALUE]
```

**Example**

```yaml
on:
  workflow_dispatch:
    inputs:
      detail:
        type: choice
        options: [short, full]
        default: short
```

**Caution:** The button appears only after the file reaches the default branch.

**Learn:** [Manual and Scheduled Runs](../../modules/m01/manual-and-scheduled-runs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch)

## schedule

Starts the workflow at fixed times. The five fields are minute, hour, day of the month, month and day of the week.

**Syntax**

```yaml
on:
  schedule:
    - cron: "MINUTE HOUR DAY MONTH WEEKDAY"
```

**Example**

```yaml
on:
  schedule:
    # Monday to Friday, 09:43 UTC
    - cron: "43 9 * * 1-5"
```

**Caution:** The time is UTC unless you add `timezone`, and a run can start late. In a public repository, the schedule is turned off after 60 days without activity.

**Learn:** [Manual and Scheduled Runs](../../modules/m01/manual-and-scheduled-runs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## workflow_call

Lets another workflow call this file as a job, with declared inputs and secrets.

**Syntax**

```yaml
on:
  workflow_call:
    inputs:
      NAME:
        type: string
        required: true
```

**Example**

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        required: true
```

**Caution:** Each input needs a `type`. A secret that the caller sends and this file does not declare is an error.

**Learn:** [Reusable Workflows](../../modules/m08/reusable-workflows/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_call)

## branches

Limits an event by the name of the branch. In `pull_request`, it is the branch that will receive the change.

**Syntax**

```yaml
on:
  push:
    branches: [PATTERN, PATTERN]
```

**Example**

```yaml
on:
  push:
    branches: [main, "release/**"]
```

**Caution:** A name that does not exist, such as `master` in a repository that uses `main`, gives no error. The run just never starts.

**Learn:** [Events and Filters](../../modules/m01/events-and-filters/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpull_requestpull_request_targetbranchesbranches-ignore)

## tags

Starts the workflow only when a tag with a matching name is pushed, for example to publish a release.

**Syntax**

```yaml
on:
  push:
    tags: [PATTERN]
```

**Example**

```yaml
on:
  push:
    tags: ["v*"]
```

**Caution:** If you push more than three tags at once, for example with `git push --tags`, GitHub starts nothing. Push one tag by its name.

**Learn:** [A Release from a Tag](../../modules/m06/release-from-a-tag/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushbranchestagsbranches-ignoretags-ignore)

## paths

Starts the workflow only if at least one changed file matches a pattern.

**Syntax**

```yaml
on:
  push:
    paths: [PATTERN, PATTERN]
```

**Example**

```yaml
on:
  push:
    branches: [main]
    paths: ["app/**", "tests/**", ".github/workflows/tests.yml"]
```

**Caution:** Do not use it on the workflow of a required check. If the run never starts, the check stays pending and blocks the merge.

**Learn:** [Required Checks](../../modules/m03/required-checks/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore)

## types

Chooses which activities of an event start the workflow, such as the opening of a pull request.

**Syntax**

```yaml
on:
  pull_request:
    types: [ACTIVITY, ACTIVITY]
```

**Example**

```yaml
on:
  pull_request:
    types: [opened, reopened, synchronize, edited]
```

**Caution:** Your list replaces the default one. With only `opened`, the commits that you send later are never tested; `synchronize` covers them.

**Learn:** [Events and Filters](../../modules/m01/events-and-filters/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onevent_nametypes)

---

[Guide](../../README.md) · [Reference](../README.md) · [Next: Workflow and Job Keys](../workflow-and-job-keys/README.md)
