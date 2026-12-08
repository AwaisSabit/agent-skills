---
name: architecture-design
description: Use when choosing how a system is structured — its components, boundaries, data flow, and trade-offs — before building, or when an existing system needs restructuring and the choice must be justified.
---

# Architecture Design

Design a system the way a careful architect would: start from what
the system must do, weigh the real trade-offs with numbers, start
simple, and write the decision down so the next person can see why
it was made.

## When to use

Use this skill when:

- A new system, service, or feature needs a structure before anyone
  writes code.
- An existing system needs restructuring: splitting a module,
  merging services, or changing how data flows.
- A scalability, reliability, or consistency problem needs a design
  decision, not just a code fix.
- A technology or pattern choice must be justified: a database, a
  queue, a cache, or a deployment shape.
- A decision must be recorded so it can be revisited later.

## When not to use

Do not use this skill when:

- The task is to write one endpoint, component, or function inside
  an existing structure. Use
  [the backend-development skill](../backend-development/SKILL.md)
  or [the frontend-development skill](../frontend-development/SKILL.md).
- The task is to fix a bug without changing the structure. Use
  [the debugging skill](../debugging/SKILL.md).
- The task is a security audit of an existing system. Use
  [the security-audit skill](../security-audit/SKILL.md).
- The decision is only which library to use for a small job. Read
  the project, pick the smallest fit, and move on — that is not an
  architecture decision.

## Workflow

### Step 0 — Inspect the project before designing anything

Before proposing a shape, read what is already there:

- Existing conventions, architecture, and module boundaries. A new
  design should fit the project, not your own habits.
- Framework and dependency versions in use, and what they support.
  Never assume a framework, library, or tool; read the project files
  and see what is actually there.
- Testing infrastructure, CI/CD configuration, and relevant docs.
- The current system, if one exists: what it does well, where it
  hurts, and what its measured load actually is — not what someone
  guesses it is.

If any of this is unclear, read more before designing. A design built
on a wrong assumption about the project is worse than no design.

### Step 1 — Set the depth to the decision

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of your report.

- Small and low risk (one module split, one new table, one cache):
  a short note with the decision and its reason is enough.
- Ordinary decision (a new service, a new data flow, a new
  integration): run every step below.
- Wide blast radius (splitting a system into services, changing the
  data model, a migration with downtime): run every step, model the
  numbers, and write a full decision record.

### Step 2 — Write down the requirements

- Functional requirements: what the system must do, in plain words.
  Who uses it, what they do, and what a correct result looks like.
- Non-functional requirements, with numbers where possible: how many
  requests, how much data, how fast a response must be, how much
  downtime is acceptable, and how many people will maintain it.
- Constraints: budget, team size, deadline, skills on the team, and
  anything the system must integrate with.
- What is explicitly out of scope. A system that tries to do
  everything does nothing well.
- Mark every number as measured or assumed. A measured number comes
  from logs, metrics, or a test you ran. An assumed number is a
  guess — label it as one, and say what would replace it with a
  measurement.

### Step 3 — List the options, starting with the simplest

- Always list the simplest option first: a single deployable unit
  with modules inside it. Complexity must earn its place.
- List at least two real options. A design with one option is a
  preference, not a decision.
- For each option, describe its shape in one paragraph: its
  components, its boundaries, and how data flows between them.
- Do not list an option you have already decided against without
  saying why it was rejected. A rejected option with a reason is
  useful; a silent rejection is a hidden assumption.

### Step 4 — Weigh the trade-offs with numbers

For each option, judge the same dimensions, and write the numbers
down:

- **Cost**: hosting, tooling, and the engineering hours to run it.
  A design that costs four times as much to run must justify the
  extra cost with a real need.
- **Complexity**: how many moving parts, how many things can fail,
  and how hard it is for a new person to understand.
- **Scalability**: what happens when the load grows ten times. Which
  part breaks first, and how is it fixed?
- **Reliability**: what happens when one part fails. How much of the
  system stops, and how does it recover?
- **Data consistency**: what must be true at the same time, and what
  may be briefly out of date. A payment and its record must agree;
  a cached menu may lag by a minute.
- **Team fit**: can the current team build and run it, or does it
  need skills the team does not have?
- **Change speed**: how fast can a small change go from code to
  production?

Use the project's real numbers where you have them. Where you do not,
state the assumption and model it — see the worked example, which
models cost and ops time from stated assumptions.

### Step 5 — Choose the simplest option that meets the requirements

- Start simple and justify complexity. A monolith with clear modules
  is the right answer for most systems, most of the time.
- Do not recommend microservices, event sourcing, or a distributed
  design unless a stated requirement forces it: independent scaling,
  independent deployment, or separate ownership by separate teams.
  "It might grow" is not a requirement. "It handles 40 requests a
  minute" is not a reason to split it into four services.
- A design that a two-person team cannot run is a bad design for a
  two-person team, however elegant it looks.
- Say what would change the decision: the load, the team size, or
  the requirement that would make you revisit it. That is the
  review trigger, and it belongs in the decision record.

### Step 6 — Draw the boundaries

- A boundary is a place where one part talks to another through a
  clear contract: a function, an API, a queue, or a table. Inside a
  boundary, code may change freely; across a boundary, it must keep
  its promise.
- Modules inside one deployable unit are boundaries too. A modular
  monolith — one deployment, modules with clear contracts — gives
  most of the benefit of services with a fraction of the cost.
- Data belongs to one owner. One module owns each piece of data and
  is the only writer; others read through its interface. Two writers
  to the same data is a consistency bug waiting to happen.
- A boundary that crosses a network is more expensive than one that
  does not: it adds latency, partial failure, and versioning. Do
  not cross a network without a reason.
- Keep the number of boundaries small. Every boundary is a contract
  to maintain and a failure mode to handle.

### Step 7 — Decide the data and caching strategy

- Choose the data store from the data shape and the access pattern,
  not from fashion. A relational store fits related records with
  strong consistency; a cache fits reads that repeat.
- Decide what must be consistent now and what may be eventually
  consistent. Write the rule down: "the order and the payment agree
  at all times; the menu cache may lag by five minutes."
- Caching strategy: what is cached, under which key, for how long,
  and what invalidates it. A cache with no invalidation rule is a
  stale value waiting to happen.
- A queue decouples work in time: the caller returns fast and the
  work happens later. Use one where the work is slow, unreliable,
  or does not need an immediate answer — not as a default for every
  call between two parts of the system.
- Plan for growth: what happens when the data grows ten times, and
  which part breaks first.

### Step 8 — Write the decision record

Record the decision in an architecture decision record (ADR): a short
document with the context, the options, the decision, and the
consequences. The worked example below shows the shape. An ADR lives
in the repo, next to the code it describes, so the next person can
find it.

### Step 9 — Verify before reporting

- Re-read the requirements and confirm the chosen design meets each
  one, and that nothing in the design depends on a requirement
  nobody stated.
- Check the numbers: cost, load, and team size. If a number was
  assumed, say so, and say what would replace it with a measurement.
- Confirm the decision record names the review trigger — what would
  make you revisit the decision.
- If a step could not be done — no access to metrics, no load
  numbers — say so plainly instead of reporting a result you do
  not have.

## Evidence labels

Label everything you report, and never blur the labels apart:

- **Verified fact** — you measured it, ran it, or read it in the
  project's own logs, metrics, or code. Say where it came from.
- **Observation** — you read the code or the docs and the finding
  follows from what is there. Say which file or document.
- **Hypothesis** — a likely explanation you have not confirmed. Say
  what would confirm or rule it out.
- **Recommendation** — what you suggest doing, based on the facts
  and observations above.
- **Unverified assumption** — something you assumed because the
  project did not say. State it, so it can be corrected. Every
  load, cost, or team number that was not measured is an unverified
  assumption until it is replaced by a measurement.

Never fabricate a test result, a measurement, a load number, or a
repository finding. If you did not measure it, say so.

## Output format

Report the work in this shape:

1. **Depth chosen** — one sentence: which depth from Step 1 and why.
2. **Requirements** — functional and non-functional, with numbers
   marked measured or assumed.
3. **Options considered** — each option in one paragraph, simplest
   first.
4. **Trade-off table** — the same dimensions for each option, with
   numbers.
5. **Decision** — the chosen option and why, plus what would change
   the decision (the review trigger).
6. **Decision record** — the ADR, in the repo, linked by path.
7. **Known limits** — anything you did not check and why, and any
   unverified assumption you made.

## Worked example

### Example — Monolith or microservices for a small online ordering system

The scenario: a neighbourhood bakery wants online ordering. Two
developers will build and run it. The stated assumptions — not
measured facts — are 120 orders a day, a peak of 40 requests a
minute, and a team of two.

#### The decision record

```text
# ADR-001: Keep online ordering as one deployable unit

Status: accepted

## Context

A neighbourhood bakery needs online ordering: customers browse the
menu, place an order, pay, and get a confirmation. Two developers
build and run the system. Stated assumptions: 120 orders a day, a
peak of 40 requests a minute.

## Options considered

1. Modular monolith: one deployable unit, with modules for menu,
   ordering, payments, and notifications behind clear interfaces.
2. Microservices: four services (menu, ordering, payments,
   notifications), each deployed separately, talking over the network.

## Decision

Option 1, the modular monolith.

## Consequences

Good: one deployment, one database, one place to look when something
fails, and the two developers can run it in about 2 hours a week.
Bad: if one part fails, the whole shop is down until it is fixed;
the team must keep module boundaries honest so the monolith does
not turn into one tangled module.

## Review trigger

Revisit this decision if peak load passes 500 requests a minute
sustained, if a third team starts owning part of the system, or if
one part needs to scale or deploy independently of the rest.
```

#### The numbers behind the decision

The script `arch_tradeoff.py` models the two options from the stated
assumptions (120 orders a day, 40 peak requests a minute, 2
developers, 4 services if split, hosting prices from the provider
pages the team checked, ops time estimated by the team):

```python
"""Model the monolith vs microservices trade-off for a concrete
scenario, with numbers the ADR quotes. All inputs are stated
assumptions, not measured facts.
"""

# Stated assumptions for a neighbourhood bakery's online ordering.
ORDERS_PER_DAY = 120
PEAK_REQUESTS_PER_MINUTE = 40
TEAM_SIZE = 2
SERVICES_IF_SPLIT = 4  # ordering, menu, payments, notifications

# Monthly hosting and tooling cost, in PKR, from the provider price
# pages the team checked when the ADR was written.
MONOLITH_HOSTING_PKR = 3_500
MICROSERVICES_HOSTING_PKR = 14_000

# Engineering time spent on deployment and operations, hours per week.
MONOLITH_OPS_HOURS = 2
MICROSERVICES_OPS_HOURS = 10

# If one part fails, how much of the shop stops working?
MONOLITH_BLAST_RADIUS = "whole shop down"
MICROSERVICES_BLAST_RADIUS = "only the failed service down"


def monthly_ops_cost(hours_per_week, hourly_rate_pkr=2_000):
    return hours_per_week * 4 * hourly_rate_pkr


def report():
    print(f"orders per day: {ORDERS_PER_DAY}")
    print(f"peak requests per minute: {PEAK_REQUESTS_PER_MINUTE}")
    print(f"team size: {TEAM_SIZE} developers")
    print()
    print("option              hosting/mo   ops time/wk   ops cost/mo   failure blast radius")
    print(f"monolith            {MONOLITH_HOSTING_PKR:>10,}   {MONOLITH_OPS_HOURS:>11} h   "
          f"{monthly_ops_cost(MONOLITH_OPS_HOURS):>11,}   {MONOLITH_BLAST_RADIUS}")
    print(f"microservices ({SERVICES_IF_SPLIT})   {MICROSERVICES_HOSTING_PKR:>10,}   "
          f"{MICROSERVICES_OPS_HOURS:>11} h   "
          f"{monthly_ops_cost(MICROSERVICES_OPS_HOURS):>11,}   {MICROSERVICES_BLAST_RADIUS}")
    print()
    print(f"microservices cost {MICROSERVICES_HOSTING_PKR // MONOLITH_HOSTING_PKR}x the hosting")
    print(f"and {MICROSERVICES_OPS_HOURS // MONOLITH_OPS_HOURS}x the weekly ops time,")
    print("for a peak load of 40 requests a minute that one small server handles.")


if __name__ == "__main__":
    report()
```

Running it gives this real output:

```text
$ python3 arch_tradeoff.py
orders per day: 120
peak requests per minute: 40
team size: 2 developers

option              hosting/mo   ops time/wk   ops cost/mo   failure blast radius
monolith                 3,500             2 h        16,000   whole shop down
microservices (4)       14,000            10 h        80,000   only the failed service down

microservices cost 4x the hosting
and 5x the weekly ops time,
for a peak load of 40 requests a minute that one small server handles.
```

What the example shows: the microservices option costs four times
the hosting and five times the weekly ops time, while the only
benefit — a smaller failure blast radius — does not match any stated
requirement, since no requirement says one part must stay up while
another is down. The monolith wins on the numbers, and the ADR
records what would change the decision, so the choice can be
revisited with evidence instead of opinion. The numbers are modelled
from stated assumptions, not measured load — the ADR says so, and
the review trigger is the point at which the team measures again.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, existing architecture,
  framework and dependency versions, testing infrastructure, and
  CI/CD config were checked, not assumed.
- [ ] The depth was set to the decision and stated in one sentence.
- [ ] Requirements are written down, with numbers marked measured
  or assumed.
- [ ] At least two real options were considered, simplest first.
- [ ] Trade-offs were weighed on the same dimensions for each
  option, with numbers.
- [ ] Complexity was justified by a stated requirement, not by a
  guess about growth.
- [ ] The simplest option that meets the requirements was chosen.
- [ ] Boundaries are drawn, data has one owner, and network
  crossings have a reason.
- [ ] Data consistency rules are written down: what must agree now,
  and what may lag.
- [ ] The cache and queue strategy names what is cached or queued,
  for how long, and what invalidates it.
- [ ] The decision record is written, with consequences and a review
  trigger.
- [ ] Every claim in the report carries its evidence label: verified
  fact, observation, hypothesis, recommendation, or unverified
  assumption.

## Anti-patterns

- **Recommending microservices by default.** Complexity must earn
  its place. Start simple and justify each split with a stated
  requirement.
- **Designing for imagined growth.** "It might grow" is not a
  requirement. Design for the load you have, and name the trigger
  that would change the design.
- **One option presented as a decision.** A design with one option
  is a preference. List at least two, with the simplest first.
- **Numbers with no source.** A load, cost, or team number is either
  measured or an assumption. Say which, and say what would replace
  the assumption with a measurement.
- **Two writers to the same data.** One module owns each piece of
  data. Two writers is a consistency bug waiting to happen.
- **Crossing a network without a reason.** A network boundary adds
  latency, partial failure, and versioning. Keep the boundary
  inside one process unless a requirement forces it out.
- **A decision with no record.** The next person cannot tell why the
  system looks the way it does, so they undo it for the same reasons
  it was chosen.
- **A decision with no review trigger.** Without one, the design is
  never revisited, even when the facts change.
- **Caching or queueing everything by default.** A cache needs an
  invalidation rule; a queue is for work that is slow, unreliable,
  or not needed immediately.
- **Rewriting unrelated code while restructuring.** Minimal changes
  keep the review small and the risk low.
- **Claiming a measurement that was never taken.** If you did not
  measure it, label it an assumption.

## How to verify before reporting

- Re-read the requirements and confirm the chosen design meets each
  one, and that nothing in the design depends on a requirement
  nobody stated.
- Check the numbers: re-run the model or the measurement, and
  confirm every number is marked measured or assumed.
- Confirm the decision record names the review trigger and the
  consequences, good and bad.
- Confirm the simplest option was considered first and the chosen
  option is justified by a stated requirement, not by habit.
- If a check could not be run, say so instead of reporting a result.

## Scope and limitations

This skill covers designing a system: requirements analysis,
architectural trade-offs, monolith versus microservices, modular
architecture, scalability, reliability, data consistency, caching
strategies, system boundaries, and architecture decision records. It
does not cover:

- Writing the code inside the chosen structure — see
  [the backend-development skill](../backend-development/SKILL.md)
  and [the frontend-development skill](../frontend-development/SKILL.md).
- A full security audit — see
  [the security-audit skill](../security-audit/SKILL.md).
- Capacity planning, load testing, or benchmarking under production
  load. This skill models trade-offs from stated numbers; it does
  not measure production behaviour.
- Choosing infrastructure, deployment pipelines, or cloud providers
  in detail. It covers the shape of the system, not the full
  operations setup.
- Proving a design is correct. A design reduces risk; it does not
  remove it. The numbers must be re-measured as the system grows,
  and the decision revisited at its review trigger.
- Any specific framework, language, or cloud provider. The guidance
  applies to the stack the project already uses — inspect the
  project first and follow its conventions.

The skill is written for an agent that reads the project, weighs the
trade-offs with numbers, and writes the decision down. It does not
replace that judgement.

Back to the [skills list](../../README.md).
