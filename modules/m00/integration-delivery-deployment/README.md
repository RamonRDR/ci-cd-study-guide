# Integration, Delivery and Deployment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Tell continuous integration, continuous delivery and continuous deployment apart in a real sequence of steps

## Prerequisites

[Why Automate](../why-automate/README.md).

## Concepts

Three names are often used as if they were one. Each says how far a change goes by itself.

- **Continuous integration:** people join small changes to the main branch often, and a pipeline checks each one. The question is: does this change work together with the rest?
- **Continuous delivery:** in addition, the main branch is always ready to be released, and releasing is a safe, routine action. A person decides when.
- **Continuous deployment:** nobody decides. Each change that passes the checks goes to the users.

Two more words help. An artifact is the file that the pipeline produces, for example a package. A deployment puts one version of it to run in one environment.

Delivery and deployment are both shortened to CD, so ask which one a text means. The [DORA definition](https://dora.dev/capabilities/continuous-delivery/) also separates them: delivery is the ability to release on demand, and it does not oblige you to release every change.

## Examples

This is the path that a Stockline change follows at the end of this guide. The names are steps, not commands:

```text
1. open a pull request
2. run the tests
3. join the change to main
4. run the tests on main and build the package once
5. store the package with its checksum
6. put the package to run in a test environment and check it
7. wait for the approval of a person
8. put the same package to run in production and check it
```

## Expected results

Steps 1 to 4 are continuous integration. With steps 5 and 6, any version of `main` can be released: that is continuous delivery, and step 7 is where the person decides. If the team removes step 7 and nothing else waits, it becomes continuous deployment.

Notice "build once" and "the same package". If step 8 built the code again, production could receive something that nobody tested.

## Common errors

Saying "we have CI" because a tool is configured, while changes stay weeks in separate branches: the integration is not continuous. Treating continuous deployment as the final level that every team must reach: a mobile app or a regulated product may have good reasons to stop at delivery. Calling a step that only copies files a deployment, without checking that the new version answers.

## Safety

The further a pipeline goes alone, the more it can break alone. Before you remove a human approval, you need checks that you trust and a tested way to return to the previous version. A later module builds both.

## Guided activity

Three teams describe how they work. For each one, say which of the three practices it has, and point to the sentence that proves it.

1. "Each pull request runs the tests, and we join several per day. Once a month, one person builds the program on a laptop and copies it to the server."
2. "Each change on main becomes a package that is tested in an environment like production. On Tuesdays the product owner presses a button to publish the latest one."
3. "We have a pipeline that publishes everything that reaches main. We have no tests yet, and branches live for about a month."

Then write what the first team should change first. Compare with the [answer](../answers/README.md#integration-delivery-and-deployment).

## Summary

Integration checks each small change with the rest. Delivery keeps `main` ready, and a person decides when to release. Deployment releases each approved change without that decision. In all three, build once and use the same package.

## Navigation

[Guide](../../../README.md) · [Previous: Why Automate](../why-automate/README.md) · [Next: The Stockline Project](../the-stockline-project/README.md)
