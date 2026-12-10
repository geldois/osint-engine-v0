# Deployment — what it does

Nothing runs this repository in production any more, and no workflow builds, publishes or deploys anything: the only
pipeline is the one that tests. What remains of the deployment layers is kept in the repository frozen, as a record of
how a single Ubuntu host was provisioned and updated, and nothing maintains it, runs it or is allowed to depend on it.
Those files stay under the same gates as every other file, so a frozen file that stops satisfying a gate is the only
thing that can force an edit to it.

## Decisions

The layers are frozen rather than deleted: the host-provisioning script, the production compose overlay with its reverse
proxy, the two host-side commands and the image build context are a worked example of a one-host deployment, and
removing them would discard that with no gain, since keeping them costs nothing once no workflow reads them. The
alternative of keeping the publish step alive was rejected because an image nobody pulls is a cost with no consumer.

The default branch is guarded by a branch ruleset with no bypass actor, so no administrator is exempt: it cannot be
deleted or force-pushed, merge commits cannot be pushed to it, and the continuous-integration check named `Test` must
already have passed on the exact commit before the branch can move there. No pull request is required, because the only
writer pushes a working branch, waits for its check and fast-forwards the default branch, which the repository's git
configuration already forbids doing any other way; requiring one would block that flow without adding a reviewer. The
check is matched by its exact name, so renaming the job in the workflow means renaming it in the ruleset first, or every
push to the default branch is refused until the ruleset is edited. The check does not require the branch to be up to
date with the default branch, and the repository's default workflow token permission is read-only, which the workflows
narrow further per job.

The key of the providers' live check lives in an environment of its own, readable only by the periodic workflow.

## Consequences

The frozen files describe a host and a domain that no longer exist, so none of them can be run as they stand against
anything real; reviving the deployment means treating them as a starting point to re-verify, never as a working recipe.

The application image can still be built from the frozen build context by hand, and its tests and pinned tool versions
are still checked, but nothing publishes it.

The frozen compose overlay carries two limits it will never be fixed for: it is a single machine with no orchestrator,
so a crashed container only comes back through the restart policy and there is no rolling update or second replica; and
it trusts every peer for the forwarded client address, because the compose network has no fixed subnet. The second is
safe only while nothing but the proxy can reach the application, and a deployment revived from it must pin the network
and trust only that range first.
