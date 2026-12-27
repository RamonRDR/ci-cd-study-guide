# What a Deployment Changes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Tell a release from a deployment and list what changes when a version goes live

## Prerequisites

[Correcting a Release](../../m06/correcting-a-release/README.md). For the example, Docker on your machine; without it, you can follow by reading.

## Concepts

A release makes a version available. Nobody has to use it. A deployment puts one version to run in one place, and from that moment people feel it. You can release without deploying, and you can deploy the same version again without any release.

Before a deployment, write down what it changes. Four questions cover most cases:

| Question | Example | To go back |
|---|---|---|
| Which image? | From one digest to another | Run the previous digest |
| Which configuration? | The port, the address of the database | Put the old value back, if someone wrote it down |
| Which data? | A new column, movements recorded by the new version | Often not possible by changing the image |
| Who is affected? | Everybody during a short stop, or only one client | Tell them before, and again after |

This guide has no real server. In the pipeline, the "server" is a container that lives for some seconds inside the job. On your computer, it is a container that stays until you stop it. The steps are the ones of a real deployment, but the machine, the users and the data are not.

## Examples

Stockline has two new files for this module. `compose.yaml` describes how to run it: the image, the port and a volume, which is a place for data that survives the container. Docker Compose, a part of Docker, reads this file. `tools/check_deployment.py` comes later. On a new branch, from the folder that contains the two repositories:

```bash
cp ci-cd-study-guide/stockline/compose.yaml stockline-practice
cp ci-cd-study-guide/stockline/tools/check_deployment.py stockline-practice/tools
```

Join them to `main` by pull request. Then, in `stockline-practice`, build an image and make your first deployment. In Bash:

```bash
docker build --tag stockline:local --build-arg VERSION=0.2.0 .
export STOCKLINE_IMAGE=stockline:local
docker compose up --detach --wait
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
```

In PowerShell, the second and the last lines are different:

```powershell
$env:STOCKLINE_IMAGE = "stockline:local"
Invoke-RestMethod http://127.0.0.1:8090/movements -Method Post -Body '{"sku": "BOLT-M8", "change": 10}'
```

`--detach` gives the terminal back, and `--wait` waits until the `HEALTHCHECK` of the image says healthy.

## Expected results

On a Linux machine, the last lines were:

```text
 Container stockline-api-1 Started
 Container stockline-api-1 Waiting
 Container stockline-api-1 Healthy
{"sku": "BOLT-M8", "quantity": 10}
```

A version is running, and no release was made. If you forget the variable, Compose stops and asks which image to run. The file has no default on purpose: "the usual one" is not an answer in a deployment.

## Common errors

Saying "it is released" when you mean "it is running": two people then wait for each other. Listing only the image: many problems come from a variable that changed in the same minute. Forgetting that the new version writes data: the image goes back, and what it wrote stays.

## Safety

`docker compose down` removes the container and keeps the volume. With `--volumes`, it also deletes the data. In this guide the data is invented, so you can use it to clean. On a real server, that option erases the stock of the company.

## Guided activity

Part one. For each event, say if it is a release, a deployment, both or neither, and which of the four answers changes:

1. You publish the page of v0.2.1, and production keeps running 0.2.0.
2. Production goes from 0.2.1 back to 0.2.0.
3. In the registry, the tag `main` now points to another image.
4. Version 0.3.0 starts in production and adds a column to the table.

Part two. With the container of the example still running, set the variable `STOCKLINE_PORT` to `8095`, in the same way as the other one, and run `docker compose up --detach --wait` again. Before you ask, predict: which version answers on 8095, how many bolts does `/stock` show there, and what answers on 8090?

Finish with `docker compose down --volumes` and a new terminal, so that the variables disappear. Compare with the [answer](../answers/README.md#what-a-deployment-changes).

## Summary

A release makes a version available, and a deployment makes it run. Before each deployment, write which image, which configuration, which data and which people change, and how each one goes back.

## Navigation

[Guide](../../../README.md) · [Next: Environments and Approval](../environments-and-approval/README.md)
