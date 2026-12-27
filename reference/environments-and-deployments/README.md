# Environments and Deployments

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

The environment of a job and the rules that decide who and what reaches it.

## environment

Connects a job to an environment, such as `staging`. The job waits for the rules of the environment, and GitHub records a deployment.

**Syntax**

```yaml
environment: NAME
```

**Example**

```yaml
runs-on: ubuntu-latest
timeout-minutes: 10
environment: staging
```

**Caution:** A misspelled name gives no error: GitHub creates a new environment without any protection. Create and protect it in Settings first.

**Learn:** [Environments and Approval](../../modules/m07/environments-and-approval/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idenvironment)

## environment.url

Records an address with the deployment, so people can open what was deployed.

**Syntax**

```yaml
environment:
  name: NAME
  url: ADDRESS
```

**Example**

```yaml
environment:
  name: staging
  url: ${{ steps.address.outputs.url }}
```

**Caution:** The address is only a link and does not prove that the version works. A step of the job must check that.

**Learn:** [Deploying to Staging](../../modules/m07/deploying-to-staging/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#example-using-environment-name-and-url)

## Required reviewers

Makes the job wait until one of up to six chosen people or teams approves it.

**Syntax**

```text
Settings > Environments > NAME > Required reviewers
```

**Example**

```text
Environment: production
Required reviewers: ana
Prevent self-review: on
```

**Caution:** Without "Prevent self-review", a reviewer who started the run can approve it alone. A job that nobody approves in 30 days fails.

**Learn:** [Environments and Approval](../../modules/m07/environments-and-approval/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#required-reviewers)

## Wait timer

Holds the job for a number of minutes before it starts, from 1 to 43,200, which is 30 days.

**Syntax**

```text
Settings > Environments > NAME > Wait timer
```

**Example**

```text
Environment: production
Wait timer: 10 minutes
```

**Caution:** It only gives people time to stop a deployment. When the time ends the job goes on, even if nobody looked.

**Learn:** [Environments and Approval](../../modules/m07/environments-and-approval/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#wait-timer)

## Deployment branches and tags

Limits which branches or tags can use the environment, by a pattern for each type.

**Syntax**

```text
Settings > Environments > NAME > Deployment branches and tags
```

**Example**

```text
Environment: production
Selected branches and tags
  Tag: v*
```

**Caution:** A rule for branches does not cover tags, and the other way around. Without any rule, a job from any branch can ask for the environment.

**Learn:** [Environments and Approval](../../modules/m07/environments-and-approval/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#deployment-branches-and-tags)

## Environment secrets

Keeps a secret that only the jobs of one environment receive, after its rules have passed.

**Syntax**

```bash
gh secret set NAME --env ENVIRONMENT
```

**Example**

```yaml
environment: production
steps:
  - name: Look for the key
    env:
      WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
    run: test -n "$WAREHOUSE_KEY"
```

**Caution:** The job reads it with the same `secrets.NAME`. If it forgets `environment`, it receives the secret of the repository with that name, or an empty text.

**Learn:** [Environments and Approval](../../modules/m07/environments-and-approval/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#environment-secrets)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Artifacts, Cache and Packages](../artifacts-cache-and-packages/README.md) · [Next: Actions on the Command Line](../actions-command-line/README.md)
