# Checks After Deployment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide with health, version and one real operation whether a deployment worked

## Prerequisites

[Deploying to Staging](../deploying-to-staging/README.md).

## Concepts

The tests ran before the image existed. They cannot know if the port is open, if the volume accepts writing or if the server received the right image. After the deployment, something must ask the running service, from outside, as a client does.

`tools/check_deployment.py` asks three questions, in this order, and stops at the first bad answer:

| Question | It finds | It does not find |
|---|---|---|
| Is it healthy? | A program that did not start or cannot read its data | A healthy program that cannot do its work |
| Is it the expected version? | The old image still running | The right version with a wrong configuration |
| Does one real operation work? | A service that answers and is useless | What this operation does not touch |

The operation records one unit of an invented product, `DEPLOY-CHECK`, and takes it out. The stock ends as it started. Choose the operation that your users would miss first.

## Examples

Here is a deployment with a good image and a bad line of configuration. Deploy `stockline:local` as in the first lesson. Then create the file `broken.yaml` in `stockline-practice`. It is a bad example on purpose: `:ro` makes the data read-only.

```yaml
# Bad example: the service cannot write its data.
services:
  api:
    volumes:
      - data:/data:ro
```

```bash
docker compose --file compose.yaml --file broken.yaml up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8090 0.2.0
```

In the pipeline, the check goes in `image.yml`. The job `image` gives the version that it read from the code, before its `steps`:

```yaml
    outputs:
      version: ${{ steps.source.outputs.version }}
```

The job `staging` changes to `needs: [image, publish]` and receives this step, between "Put the image to run" and "Record what is running":

```yaml
      - name: Check it from outside
        env:
          VERSION: ${{ needs.image.outputs.version }}
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
```

Now production can exist. Copy the whole job `staging` to a new job `production`. Change its name, `environment`, the group and the title of the summary, and write `needs: [image, publish, staging]`. It uses the same digest, and it waits for your approval.

## Expected results

On a Linux machine, Compose said `Healthy` for the broken deployment. The check did not agree, and ended with code 1:

```text
ok  healthy
ok  version 0.2.0
deployment refused: Remote end closed connection without response
```

`docker compose logs` gives the cause: `attempt to write a readonly database`. All the 9 tests had passed, and they were right. The good deployment gave this, on the machine and also in `staging` and `production` of the workflow run with act, which does not wait for an approval:

```text
ok  healthy
ok  version 0.2.0
ok  one movement in and one out
The deployment works.
```

## Common errors

Checking from inside the container: the port and the network stay out of the test. Asking for the version without comparing: a green line shows the old number, and nobody reads it. Checking only in staging: production has another configuration, and that is the part that can be wrong.

## Safety

In a real production, the check writes in real data. Agree on a product or an account that exists only for it, so that reports can leave it out. If it stops between the two movements, one unit stays, and someone must take it out. Never use a real customer.

## Guided activity

Three more deployments go wrong. For each one, predict which question finds the problem, or that none does:

1. The server kept 0.2.0, and the check expects 0.2.1.
2. The address of the database points to a folder that does not exist.
3. The new image has an error in one line: `/stock` always answers `{}`.

Try the first two. For number 1, deploy again without `broken.yaml` and run the check with `0.2.1`. For number 2, put this in `broken.yaml`, deploy with it and add `--wait 5` to the check:

```yaml
# Bad example: this folder does not exist in the image.
services:
  api:
    environment:
      STOCKLINE_DB: /missing/stockline.db
```

For number 3, write the question that is missing. Then delete `broken.yaml`, run `docker compose down --volumes` and compare with the [answer](../answers/README.md#checks-after-deployment).

## Summary

Healthy means that the program can answer. Compare the version, do one real operation from outside, and only then say that the deployment worked. Know also what your check does not ask.

## Navigation

[Guide](../../../README.md) · [Previous: Deploying to Staging](../deploying-to-staging/README.md) · [Next: Rolling Back](../rolling-back/README.md)
