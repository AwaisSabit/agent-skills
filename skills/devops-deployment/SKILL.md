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

- One command builds the project from a clean checkout, with no
  manual steps and no state left over from a previous build.
- Dependencies are pinned: a lock file, exact versions, or a
  container image digest. A build that picks up the newest version
  of a dependency on its own will break on a day nobody chose.
- The build runs the same way locally and in CI. If it only works
  on one machine, it is not reproducible.
- Build artefacts are versioned and stored, so a release can be
  re-deployed from the stored artefact instead of rebuilt. Never
  deploy from a developer's working copy.

### Step 2 — Keep CI fast, honest, and blocking

- CI runs on every change: the tests, the linter, and the checks
  the project already has. A check that runs but does not block a
  merge is decoration.
- Keep CI fast enough that people wait for it. A pipeline that
  takes an hour gets skipped, worked around, or ignored. Split
  slow suites, cache dependencies, and run independent jobs in
  parallel.
- A red build blocks the merge. If a failing check can be merged
  anyway, fix the process — do not train the team to ignore red.
- Never commit a fix that only makes CI pass by weakening a check,
  skipping a test, or hiding a failure. That is not a fix.

### Step 3 — Separate configuration from code, per environment

- Configuration that changes between environments — URLs, feature
  flags, timeouts, log levels — lives outside the code, in
  environment variables or a config file per environment. The same
  artefact deploys to every environment; only the config changes.
- Every environment is named and documented: what it is for, who
  can deploy to it, and what data it holds. Production data never
  appears in a non-production environment.
- Config changes are reviewed like code changes. A wrong value in
  a config file can take a service down as surely as a wrong line
  of code.
- Check config before deploying, not after: required keys present,
  values in range, URLs reachable where they should be. The
  worked example below shows a check script doing exactly this.

### Step 4 — Choose a deployment strategy that fits the risk

- **Rolling deploy:** replace instances a few at a time. Simple,
  and the service stays up. A bad release affects a fraction of
  traffic before it is noticed.
- **Blue-green:** run the new version beside the old one, switch
  traffic over, keep the old one ready. Fast rollback, but it
  costs double the capacity during the switch.
- **Canary:** send a small share of traffic to the new version
  first, watch it, then widen. Best for risky changes; needs
  traffic splitting and good metrics.
- **Recreate:** stop the old version, start the new one. Only
  acceptable where brief downtime is fine.

Pick the simplest strategy that the risk allows. A canary for a
typo fix is wasted effort; a recreate deploy for a payment service
is a risk nobody agreed to. Record which strategy was chosen and
why.

### Step 5 — Plan the rollback before deploying

Every deployment carries a rollback plan, written before the
deploy starts:

- How to roll back: the previous artefact, the previous config,
  and the exact command or button.
- How to know a rollback is needed: the error rate, the latency,
  or the health check that says the release is bad, and who
  decides.
- How long a rollback takes, and whether data written by the new
  version is still readable by the old version. A migration that
  the old code cannot read makes rollback unsafe — that must be
  known before the deploy, not discovered during it.
- Roll back on evidence, not on hope. If the health checks fail
  after a deploy, roll back first and investigate after. A live
  experiment on a broken system makes the outage longer.

### Step 6 — Containerise and define infrastructure as code

- A container image contains the application and its runtime
  dependencies, nothing more. It does not contain secrets, test
  data, or credentials. It runs as a non-root user where the
  platform allows it.
- Images are tagged with the release version, not only with a
  moving tag. A tag that moves cannot be rolled back to.
- Infrastructure is defined in code — a declarative file, a
  template, or a script under version control — so the environment
  can be rebuilt from the repo. Manual changes made directly in
  the console drift away from the code and are lost on the next
  rebuild.
- Infrastructure changes are reviewed like code changes, and
  applied through the pipeline, not by hand on a live system.

Note on evidence: no container image was built while writing this
skill, and no deployment was run. The worked example below verifies
a release with a script and a local scratch server — it does not
claim a Docker build or a real deployment. Do not claim a build or
a deploy you did not run.

### Step 7 — Manage secrets properly

- Secrets — passwords, tokens, API keys, private keys — live in a
  secret store or the platform's secret handling, never in the
  repo, never in a container image, never in a log, and never in
  a chat message.
- Secrets are passed to the application through the environment or
  the platform's injection, not baked into config files that are
  committed.
- Rotate a secret the moment it is exposed, and check where else
  it may have spread: logs, artefacts, old images.
- Access to secrets is limited to the people and services that
  need them. A secret every developer can read is a secret that
  has already spread.

### Step 8 — Observe the system: monitoring, logging, alerting

- **Health endpoints:** every service exposes a health check that
  answers whether it can serve traffic, not only whether the
  process is alive. A health check that always returns success is
  worse than none — it hides a dead database behind a green light.
- **Metrics:** track the numbers that say whether users are
  getting what they need — request rate, error rate, latency, and
  saturation of the resources the service depends on. Record the
  normal range, so an alert can tell normal from bad.
- **Logs:** one line per event, with a timestamp, a level, and a
  request or trace ID that follows the request across services.
  Logs carry no secrets and no personal data the service does not
  need to record.
- **Alerts:** alert on user-visible harm — errors rising, latency
  breaching what was promised, a service down — not on every
  warning. An alert that fires daily gets ignored; an ignored
  alert is the same as no alert. Every alert names who acts on it
  and what the first step is.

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
failed.

The scratch server, `server.py`, serves two endpoints on
`127.0.0.1:8765`: `/health` returns
`{"status": "ok", "version": "1.4.2"}` and `/version` returns
`{"version": "1.4.2"}`.

The release config, `release.json`:

```json
{"health_url": "http://127.0.0.1:8765/health", "version": "1.4.2", "version_url": "http://127.0.0.1:8765/version"}
```

The verification script, `verify_release.py`:

```python
"""Release-verification script: checks config, health, and version.

Usage: python3 verify_release.py release.json
Exit code 0 when every check passes, 1 otherwise.
Reads no secrets and prints no secret values.
"""

import json
import sys
import urllib.request
import urllib.error

REQUIRED_KEYS = ["version", "health_url", "version_url"]


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    return ok


def main():
    config_path = sys.argv[1]
    results = []
    try:
        with open(config_path) as f:
            config = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[FAIL] config file loads — {exc}")
        return 1
    results.append(check("config file loads", True, config_path))
    missing = [k for k in REQUIRED_KEYS if k not in config]
    results.append(check("config has required keys", not missing, f"missing: {missing}" if missing else "all present"))
    try:
        with urllib.request.urlopen(config["health_url"], timeout=5) as response:
            health = json.loads(response.read())
        ok = response.status == 200 and health.get("status") == "ok"
        results.append(check("health endpoint returns ok", ok, f"HTTP {response.status}, status={health.get('status')}"))
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as exc:
        results.append(check("health endpoint returns ok", False, str(exc)))
    try:
        with urllib.request.urlopen(config["version_url"], timeout=5) as response:
            live = json.loads(response.read())
        ok = live.get("version") == config["version"]
        results.append(check("live version matches release", ok, f"live={live.get('version')}, expected={config['version']}"))
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as exc:
        results.append(check("live version matches release", False, str(exc)))
    passed = sum(results)
    print(f"{passed}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
```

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

That second run is the point of the script: a verification step
that cannot fail is not a verification step. The release report
for this example would read: config check pass, health endpoint
pass, live version pass, 4/4 checks passed, exit code 0 — and the
critical-flow and metrics checks are listed under "Not covered",
because no real user flow and no real metrics existed for a
scratch server.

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
