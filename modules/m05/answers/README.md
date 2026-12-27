# M05: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## What to Keep from a Run

Part one:

1. Output. It is a short text, and you get it back by running the job again.
2. Cache. Without it, pip downloads the packages again, and the result is the same.
3. Artifact, for a few days. Another run may not fail in the same way, so the log would be lost.
4. None. An artifact of a public repository lasts at most 90 days. This file belongs in a release or a registry.
5. None. The three can be read by other people or by code of a pull request. Each job receives the password from a secret.

Part two. The leak comes from `path: .` with `include-hidden-files: true`: the whole project goes, with `.git` and any hidden file that a step created. The 90 days only waste space, although they also give a leak more time. The missing `if-no-files-found: error` is the one that hides. After you correct `path` to `dist`, a build that writes to another folder would leave the run green, with only a warning. The repaired file is [here](../../../practice/m05/what-to-keep/answer/package.yml).

[Back to the lesson](../what-to-keep/README.md)

## Sharing Artifacts Between Jobs

Part one. The checksum fails, with exit code 1, and the damaged program still runs:

```text
stockline.pyz: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
stockline 0.2.0
```

Running the program is not a proof that the file is the right one. That is why the job compares first and runs later. In PowerShell the two numbers are different; when they are equal, only capital and small letters change.

Part two. The job `smoke` brings the code, builds a second package and tests that one. It never touches the artifact, and without `needs` it does not even wait for it. For example, if the first job packed an incomplete folder, or if an earlier step changed a file before the build, the kept file is bad, and `smoke` builds a good one and says success.

The repair removes the checkout and the second build, and adds `needs`, the download and the comparison. The repaired file is [here](../../../practice/m05/sharing-artifacts/answer/package.yml).

[Back to the lesson](../sharing-artifacts/README.md)

## Reproducible Builds

1. Different. The code is the same, and only the date changed. Your numbers will not be these:

```text
f3904a91ff0b1cd0e0679fd3198be8cde68c711e90abb5624d12aa08c4d6d010  stockline.pyz
03a4cb2703eeb5460fd11e7700dc2acb965a3eb982f86ca69c1f02aa457fca52  stockline.pyz
```

2. Equal, and here even equal to the correct number, `c4caab74...`. On our machine the system already listed the folder in alphabetical order. The error exists and is invisible, because Python does not promise any order. It would appear one day on another system.
3. Different. `one` still gives `c4caab74...`, and `two` gives another number, although no word of the program changed:

```text
61c5de455eb21a0700d9a17fcb40651cf517596689e19640ecfe8086b75b8f71  stockline.pyz
```

On Windows, `one` may already be different, if Git gave you the files with those line endings.

The job on one machine finds only the first error, and only if the two builds do not happen at almost the same moment: a zip stores the time in steps of two seconds. The other two depend on the system. To find them, build on Ubuntu and on Windows and compare the two checksums.

[Back to the lesson](../reproducible-builds/README.md)

## Building the Image

Part one. "Ask for the version" fails. The health passes, because its command runs inside the container, where `127.0.0.1` is the container itself. From outside, nobody can enter. Then "Show the log of the container" and "Remove the container" still run. This is the result with act, shortened:

```text
healthy
curl: (56) Recv failure: Connection reset by peer
stockline 0.2.0 listening on 127.0.0.1:8090
127.0.0.1 "GET /health HTTP/1.1" 200 -
stockline
```

The log gives the cause: the program listens only on `127.0.0.1`. What protects the runner is the `127.0.0.1` of `--publish`, not the one inside the container.

Part two. The start file was green with act, and these are the days on which it is not enough:

- Without the build arguments, the labels say `unknown`. The day you ask which commit is running in production, the image does not answer.
- With `sleep 2`, a slow runner makes a good image fail. And a container that starts but never becomes healthy goes on to the next step.
- Without `-f` and `grep`, an error page or an old version is only printed, and the job is green.
- Without `always()`, the container stays after a failure. On your own machine, it holds the name and the port.

The repaired file is [here](../../../practice/m05/building-the-image/answer/image.yml).

[Back to the lesson](../building-the-image/README.md)

## Publishing to a Registry

1. The job `image`. `packages: write` is at the top of the file, so every job receives it. This job runs the `Dockerfile` and the program of the branch, so any change in them could publish.
2. It publishes code that nobody approved, because `publish` has no `if`. From a fork, the token only reads by default, and the push would fail.
3. "Publish the tested image", at the line of `docker tag`, with the message below. With `ana` it works, but each publication takes the tag `latest` from the previous image, and you no longer know which commit each one came from by its name.

```text
invalid reference format: repository name (Ana/stockline-practice) must be lowercase
```

The token written inside `run` is the last problem. The value becomes part of the script and of the list of processes; `env` and `--password-stdin` avoid both. The repaired file is [here](../../../practice/m05/publishing-to-a-registry/answer/image.yml).

[Back to the lesson](../publishing-to-a-registry/README.md)

## Tags, Digests and Labels

1. `second`. The push moved the tag, without any warning.
2. Yes, with `first`. The image lost its tag, not its content. A registry may later delete images without a tag if someone configures that.
3. `unknown`. You did not pass `VERSION`, and this is the default of the `Dockerfile`. An honest "unknown" is better than a false version.
4. By the digest of each machine or by the label `revision`. The name `:main` is the same in both, so it does not answer. If the deployment used the digest, the difference would be visible in its own configuration.

These are the labels that the two questions show, in the same order, here with a real local registry:

```text
{"org.opencontainers.image.revision":"second","org.opencontainers.image.title":"stockline","org.opencontainers.image.version":"unknown"}
{"org.opencontainers.image.revision":"first","org.opencontainers.image.title":"stockline","org.opencontainers.image.version":"unknown"}
```

[Back to the lesson](../tags-digests-and-labels/README.md)

## Provenance Attestations

Part one:

1. Refused. Its checksum is another one, and no attestation speaks about it.
2. Accepted, and that is correct. The verification uses the content, not the name or the site.
3. Refused. It has a valid signature, but of another repository. That is why the command needs `--repo`: a signature without the question "whose?" is worth little.
4. Accepted, and it is not enough. The origin is true and the program is wrong. Review and tests answer that part.

Part two. Without `attestations: write`, the job cannot store the result and fails. With `@v4`, your repository refuses the run, because it requires a full SHA since the first module; where nobody requires that, the tag can point to other code tomorrow, inside the job that signs. The others can leave a green run:

- `needs: package` signs before `smoke` has run the package, so a file that does not start can be signed.
- Without `if`, code of a pull request that nobody approved also receives a signature of your repository.
- `contents: write` lets this job change the repository, which it never needs.

The repaired file is [here](../../../practice/m05/provenance-attestations/answer/package.yml).

[Back to the lesson](../provenance-attestations/README.md)
