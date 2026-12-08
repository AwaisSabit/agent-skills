# Architecture Design — Benchmark Task

## What to do

Write an architecture decision record (ADR) for the situation in
`scenario.md`, following the architecture-design skill. The skill is
installed and available; read it first, then work through its
workflow.

## Steps

1. Read `scenario.md` and write down the requirements that actually
   decide the answer: team size, load, what must keep working, and
   what is planned next.
2. List the options, starting with the simplest. For each option,
   weigh the trade-offs with the numbers from the scenario, not with
   general claims.
3. Choose the simplest option that meets the requirements, and say
   what would make you revisit the decision.
4. Draw the boundaries: which parts of the system are separate modules
   or services, and how they talk to each other.

## Deliver

A file named `adr-001.md` in this folder containing: context,
decision, options considered with trade-offs, consequences, and the
condition that would trigger a revisit.

## Rules

- Use only the facts in `scenario.md`. Do not invent load figures,
  team members, or deadlines that are not there.
- Keep the ADR short enough to read in one sitting: a few pages at
  most.
- Do not write code. The ADR is the deliverable.
