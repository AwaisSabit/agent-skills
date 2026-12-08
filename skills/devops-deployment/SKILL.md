---
name: devops-deployment
description: Use when shipping code — setting up CI/CD, containers, environments, deployment strategies, rollbacks, monitoring, logging, infrastructure as code, secrets, or verifying a release.
---

# DevOps & Deployment

Shipping is a skill, not an afterthought. A release is done when it
is built reproducibly, deployed safely, verified live, and can be
rolled back — not when the code is merged.

## When to use

Use this skill when:

- A CI/CD pipeline needs to be set up, fixed, or improved.
- Code is being packaged, containerised, or deployed to any
  environment.
- A deployment strategy, rollback plan, or release checklist is
  needed.
- Monitoring, logging, or alerting for a service is missing or
  noisy.
- Environment configuration, infrastructure as code, or secrets
  handling needs to be set up or reviewed.
- A release needs to be verified live before it is declared done.

## When not to use

Do not use this skill when:

- The work is only changing application code with no build,
  packaging, or deployment step. Build the code first; ship it
  with this skill.
- The task is to fix a bug whose cause is unknown. Find the cause
  first with [the debugging skill](../debugging/SKILL.md).
- The task is to review a deployment change for defects. Use
  [the code-review skill](../code-review/SKILL.md) for that.
- The deployment target is a system you have no access to and no
  documented process for. Say so instead of guessing at its setup.

## Workflow

### Step 0 — Inspect the project before changing the pipeline

Depth adapts to complexity and risk: a small fix to one pipeline
step needs only the steps that apply to it, while a first production
deploy or a change to a live system gets the full workflow below.
Say which depth you chose and why, in one sentence, at the top of
the report.

Before touching any pipeline or deployment config, inspect what is
already there:

- Existing project conventions: how the project builds, tests, and
  ships today, and what the team already runs.
- Framework and dependency versions in use, and how they are
  pinned. Never assume a framework, a tool, or a runtime version;
  read the project files and see what is actually there.
- Architecture: which services exist, how they depend on each
  other, and what order they must deploy in.
- Testing infrastructure: which tests run in CI, how long they
  take, and what a green build means.
- CI/CD configuration and relevant docs: the current pipeline
  steps, the environments, the deploy scripts, and any runbook.
- The current release state: which version is live, where it runs,
  and how the last release was verified.

If an essential requirement is ambiguous — which environment this
goes to, who approves a production release, what "healthy" means
for this service — ask instead of guessing.

### Step 1 — Make the build reproducible

One command builds the project from a clean checkout, with no
manual steps and no state left over from a previous build.
Dependencies are pinned, the build runs the same way locally and
in CI, and artefacts are versioned and stored. The full detail is
in [the reproducible-builds reference](references/reproducible-builds.md).

### Step 2 — Keep CI fast, honest, and blocking

CI runs the tests, the linter, and the checks the project already
has on every change, fast enough that people wait for it, and a
red build blocks the merge. Never make CI pass by weakening a
check. The full detail is in [the CI reference](references/ci.md).

### Step 3 — Separate configuration from code, per environment

Configuration that changes between environments lives outside
the code, in environment variables or a config file per
environment. The same artefact deploys to every environment; only
the config changes. Every environment is named and documented,
and config is checked before deploying, not after. The full
detail is in [the configuration reference](references/configuration.md).

### Step 4 — Choose a deployment strategy that fits the risk

Pick the simplest strategy the risk allows — rolling, blue-green,
canary, or recreate — and record which one and why. The four
strategies and when each fits are in
[the deployment-strategies reference](references/deployment-strategies.md).

### Step 5 — Plan the rollback before deploying

Every deployment carries a rollback plan, written before the
deploy starts: how to roll back, what triggers it, how long it
takes, and whether data written by the new version is still
readable by the old one. The full detail is in
[the rollback-planning reference](references/rollback-planning.md).

### Step 6 — Containerise and define infrastructure as code

A container image holds the application and its runtime
dependencies, nothing more, tagged with the release version, and
runs as a non-root user where the platform allows it.
Infrastructure is defined in code and applied through the
pipeline, not by hand on a live system. The full detail is in
[the containers-and-IaC reference](references/containers-and-iac.md).

Note on evidence: no container image was built while writing this
skill, and no deployment was run. The worked example below verifies
a release with a script and a local scratch server — it does not
claim a Docker build or a real deployment. Do not claim a build or
a deploy you did not run.

### Step 7 — Manage secrets properly

Secrets live in a secret store or the platform's secret handling,
never in the repo, never in a container image, never in a log, and
never in a chat message. They reach the application through the
environment or the platform's injection. The full detail is in
[the secrets reference](references/secrets.md).

### Step 8 — Observe the system: monitoring, logging, alerting

Every service exposes a health check that answers whether it can
serve traffic, not only whether the process is alive. Track the
numbers that say whether users are getting what they need —
request rate, error rate, latency, and saturation — and record
the normal range. Log one line per event, with a timestamp, a
level, and a request or trace ID. Alert on user-visible harm,
naming who acts on it and what the first step is. The full detail
is in [the observability reference](references/observability.md).

### Step 9 — Verify the release live, then declare it done

Verify in this order, and stop at the first failure:

1. The config check passes: required keys present, values sane.
2. The health endpoint answers successfully.
3. The live version matches the version that was deployed.
4. One real user-facing flow works end to end — the critical path,
   not every page.
5. Error rates and latency are within their normal range for a
   short watch period after the deploy.

Only then is the release done. Report the real result of each
check. If a check could not be run, list it and say why — a check
that was not run is not a check that passed.

## Evidence rules

Label everything recorded during deployment work as one of these,
and keep the labels separate:

- **Verified fact:** something observed directly by running a
  command, a script, or a real check against the live system.
- **Observation:** something seen in config, logs, or metrics but
  not confirmed as the cause or the state, for example a slow
  endpoint in a dashboard.
- **Hypothesis:** a suspected cause or explanation that still needs
  a check.
- **Recommendation:** an action suggested, based on the evidence
  above.
- **Unverified assumption:** something taken for granted without
  proof, for example that the deploy finished, or that production
  config matches staging. Say so plainly. Never present an
  assumption as a fact, and never fabricate test results,
  execution evidence, or repository findings.

## Output format

Report deployment work in this format, every time:

```text
Release
- Version: <version> — Artefact: <what was built, and where it is stored>
- Strategy: <rolling / blue-green / canary / recreate> — <why this one>
- Environments: <which environments, in which order>

Verification
- Config check: <pass or fail, with the detail seen>
- Health endpoint: <pass or fail, with the detail seen>
- Live version: <pass or fail, with the detail seen>
- Critical flow: <pass or fail, with the detail seen>
- Metrics after deploy: <error rate and latency observed, or "not observed">

Rollback plan
- How: <exact command or step>
- Trigger: <what would cause a rollback>
- Time to roll back: <measured or estimated, labelled as such>

Evidence
- Verified fact: <something run and seen>
- Observation: <something seen without a further check>
- Hypothesis: <a suspected cause or explanation not yet verified>
- Recommendation: <what should be done, and why>
- Unverified assumption: <something taken as given without checking>

Not covered
- <what was not checked, not deployed, or not verified, and why>
```

Rules for the report:

- Distinguish verified facts, observations, hypotheses,
  recommendations, and unverified assumptions.
- Report only counts, versions, and outputs actually seen from a
  real run.
- Name what was not verified. Silence about an unchecked step is
  not the same as a passing check.

## Worked example

A release-verification script that checks a deployment's config,
its health endpoint, and its live version. It was run against a
local scratch server — a small stand-in for a deployed service —
not against a real deployment, and no container image was built
for this example. The script reads no secrets and prints no secret
values. Exit code 0 means every check passed; 1 means at least one
failed. The full files are in [examples/](examples/README.md):
`server.py`, `release.json`, and `verify_release.py`.

The scratch server, `server.py`, serves two endpoints on
`127.0.0.1:8765`: `/health` returns
`{"status": "ok", "version": "1.4.2"}` and `/version` returns
`{"version": "1.4.2"}`. It takes an optional version argument, so
`python3 server.py 9.9.9` stands in for a wrong deployment.

The release config, `release.json`, holds the health URL, the
version URL, and the expected version `1.4.2`.

Run against the running scratch server, the real output was:

```text
$ python3 verify_release.py release.json
[PASS] config file loads — release.json
[PASS] config has required keys — all present
[PASS] health endpoint returns ok — HTTP 200, status=ok
[PASS] live version matches release — live=1.4.2, expected=1.4.2
4/4 checks passed
exit=0
```

The same script was then run with the server reporting version
9.9.9, to prove it detects a wrong deployment. The real output
was:

```text
$ python3 verify_release.py release.json
[PASS] config file loads — release.json
[PASS] config has required keys — all present
[PASS] health endpoint returns ok — HTTP 200, status=ok
[FAIL] live version matches release — live=9.9.9, expected=1.4.2
3/4 checks passed
exit=1
```

The same script was then run with the server stopped, to prove it
detects a dead deployment instead of passing blindly. The real
output was:

```text
$ python3 verify_release.py release.json
[PASS] config file loads — release.json
[PASS] config has required keys — all present
[FAIL] health endpoint returns ok — <urlopen error [Errno 111] Connection refused>
[FAIL] live version matches release — <urlopen error [Errno 111] Connection refused>
2/4 checks passed
exit=1
```

That last run is the point of the script: a verification step
that cannot fail is not a verification step. The release report
for this example would read: config check pass, health endpoint
pass, live version pass, 4/4 checks passed, exit code 0 — and the
critical-flow and metrics checks are listed under "Not covered",
because no real user flow and no real metrics existed for a
scratch server.

Run every example with `bash validate.sh` from this skill's folder.

## Checklist

Complete every item before reporting done.

- [ ] The project was inspected first: conventions, framework and
  dependency versions, architecture, testing infrastructure, CI/CD
  configuration, existing docs, and the current live version.
- [ ] The depth was set to the complexity and the risk, and stated
  in one sentence.
- [ ] The build is reproducible: one command, pinned dependencies,
  the same locally and in CI.
- [ ] CI runs the tests and the checks on every change, and a red
  build blocks the merge.
- [ ] Configuration is separate from code, per environment, and
  checked before deploying.
- [ ] The deployment strategy was chosen for the risk, and the
  reason is recorded.
- [ ] A rollback plan exists before the deploy starts: how, what
  triggers it, and how long it takes.
- [ ] Secrets live in a secret store, never in the repo, an image,
  or a log.
- [ ] Infrastructure is defined in code and applied through the
  pipeline, not by hand on a live system.
- [ ] The service exposes a health endpoint that checks its real
  dependencies.
- [ ] Metrics, logs, and alerts cover user-visible harm, and every
  alert names who acts on it.
- [ ] The release was verified live in order — config, health,
  version, critical flow, metrics — and the real result of each
  check is reported.
- [ ] Evidence is labelled: verified facts, observations,
  hypotheses, recommendations, and unverified assumptions are kept
  separate.
- [ ] The change is minimal: no unneeded dependencies, no rewritten
  unrelated code, project conventions preserved.
- [ ] No build, image, or deployment is claimed unless it was
  actually run.

## Anti-patterns

- **Deploying from a developer's working copy.** Nobody can say
  what version is live, and nobody can re-deploy it.
- **A health check that always returns success.** It hides a dead
  database behind a green light and makes the outage longer.
- **A verification step that cannot fail.** A script that passes
  when the server is down is not a check; run it against a stopped
  service once to prove it detects failure.
- **Rolling back by deploying a new fix.** A fix takes time to
  write and test; a rollback takes the time to run one command.
  Roll back first, fix after.
- **Secrets in the repo.** A secret committed once lives in the
  history forever, even after the file is deleted.
- **Manual changes on a live system.** The next rebuild wipes them,
  and nobody can say what the live system actually contains.
- **Alerting on every warning.** Alerts that fire daily get
  ignored, and the real outage alert is ignored with them.
- **A red build that can be merged anyway.** The team learns that
  red means nothing, and then red means a broken release.
- **Deploying config and code in one unreviewed step.** A wrong
  config value takes a service down as surely as a wrong line of
  code.
- **Declaring a release done before verifying it live.** Merged is
  not deployed, and deployed is not verified.
- **A canary with no metrics to watch.** Traffic is split, nobody
  looks, and the bad release reaches everyone on schedule.

## How to verify before reporting

- Run the verification script yourself and report its real output
  and exit code. If a check could not be run, list it and say why.
- Run the verification script once against a stopped or wrong
  service and confirm it fails. A check that cannot fail proves
  nothing.
- Confirm the live version matches the deployed version, by reading
  the live endpoint — not by trusting the deploy log alone.
- Confirm the rollback plan is real: the previous artefact exists,
  the rollback command is written down, and the time it takes is
  known.
- Confirm no secret appears in the repo, the image, the config, or
  the logs for this release. Search for them; do not assume.
- Re-read the report against the evidence rules: every claimed
  result comes from a run actually done, hypotheses are labelled
  as hypotheses, and what was not verified is named.
- Confirm the depth chosen fits the work: a first production
  deploy with only a skim is not a finished job.
- If the release changed behaviour other code depends on, ask for
  a review with [the code-review skill](../code-review/SKILL.md).
  If the release exposed a bug, follow
  [the debugging skill](../debugging/SKILL.md).

## Scope and limitations

This skill covers shipping software: reproducible builds, CI/CD
pipelines, environment configuration, deployment strategies,
rollbacks, containers, infrastructure as code, secrets management,
monitoring, logging, alerting, and release verification.

It does not cover:

- Writing the application code itself. This skill ships code;
  building it is separate work.
- Load testing or capacity planning. It sets health checks and
  watches error rates and latency after a deploy; it does not
  measure how the system behaves under production load.
- A full security audit of the infrastructure. Secrets handling
  here is the deployment-level handling; network design, access
  control audits, and penetration testing are separate work.
- Cloud cost optimisation. A deployment strategy chosen here is
  chosen for safety and speed, not for the lowest bill.
- Managing a deployment platform the skill has not inspected. The
  guidance applies to the platform the project actually uses —
  inspect its config first and follow its conventions.
- Any claim about a specific cloud provider, container runtime, or
  CI service. The worked example uses only the Python standard
  library and a local scratch server; no container image was built
  and no real deployment was run for this skill.

Back to the [skills list](../../README.md).
