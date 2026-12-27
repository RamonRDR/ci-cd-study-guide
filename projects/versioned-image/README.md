# Versioned Image

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Build, test and publish an image that can be traced back to its commit.

**Level:** Mid-level · **Time:** 3-4 hours · **Before:** [Tags, Digests and Labels](../../modules/m05/tags-digests-and-labels/README.md)

## Context

On Tuesday a customer of the repair shop reported a wrong number. The first question was simple: which code is running? The container said `0.2.0`. The registry had one image with that name, and it had been replaced four times that week. The team needed two hours to find the commit.

Their workflow already has a job called `trace` that writes a nice table, and the table is false. You must make every published image lead back to its commit, starting only from a container that is running.

## Requirements

1. The image is built once per run, and says in its labels the version of the code, the commit and the repository. Nobody types the version.
2. Before it is published, `tools/check_deployment.py` tries it. Being healthy is not enough.
3. What is published is the image that was tested, and only from `main`.
4. Its tag is readable and no other run can have the same one: version, the first 12 characters of the commit, the number of the run and of the attempt, as in `0.2.0-ad34075b462a-17.1`.
5. `trace` can only read. It runs the image by its digest and fills the table with what the container answers, not with what the workflow already knows. It is red when the container and the run disagree.

## Start

Read [versioned-image.yml](../../practice/m09/versioned-image/start/versioned-image.yml). For each row of the table that `trace` writes, find where the value comes from. Two rows do not come from the container's own evidence, or accept a name that can move. The checker does not tell you about these two: they are the center of the project.

Keep the jobs and the order of the steps. In your practice repository, the file goes in `.github/workflows/versioned-image.yml`. It publishes under the same name as `image.yml`, with other tags, so the two can live together while you compare them.

Finish with the test of the two hours. On your computer, start the published image by its digest. Close the browser, and with only `docker` and `git`, go from the container to the diff of its commit. Measure the time.

## What the checker sees

```bash
python practice/check.py m09/versioned-image
```

It reads the build, the check, the tag, the origin of the published image and the permissions of each job. The start gives 6 problems. It cannot know if the table tells the truth or if the output has a digest: your `trace` must stop those cases by itself. Passing the checker does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| One image | Built again to publish | The tested image is the published one | Proves it by comparing the digest or the labels |
| Way back | Depends on the page of the run | Goes from the container to the commit | Does it in less than five minutes and writes the commands down |
| Honest table | Repeats what the workflow knows | Every row comes from the container | A false label makes the job red, and this was tried |
| Permissions | One list for all jobs | Only `publish` can write packages | Explains what `trace` could damage with one more |

## Extensions

1. A colleague asks for the tag `latest` "for people who only want to try it". Do you add it?
2. After a year there are 400 images. Which ones can you delete, and what must you look at first?
3. The labels are only text that the build wrote. What would convince a person who does not trust your team?

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: Pipeline with PostgreSQL](../pipeline-with-postgresql/README.md) · [Next: Tagged Release](../tagged-release/README.md)
