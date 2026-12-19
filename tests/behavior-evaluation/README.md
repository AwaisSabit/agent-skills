# Behavioural Evaluation Harness

Structural validation — checking that a `SKILL.md` is well formed —
is not enough. A skill can be valid Markdown and still produce poor
agent behaviour. This harness tests what an agent actually does when
it follows a skill, against realistic tasks with known good outcomes.

## What this harness is

For 14 of the 19 skills in this repository, there is at least one
benchmark task: a small, self-contained engineering job with a known
good outcome. The five newest skills (python-development,
machine-learning, web-scraping, cli-development, saas-multi-tenancy)
have no benchmark task yet and are recorded as not evaluated in
`results.md`. Each task folder holds the starting code in the state
the agent receives it, a task description, and the expected outcome,
written before any evaluation runs so the judgement is not fitted to
whatever the agent happened to produce.

The tasks are small by design. They show how a skill behaves on a
realistic task, not how it behaves on a large, messy, real-world
codebase. A good evaluation result is evidence, not a promise: it
shows the skill helped on that task, with that agent, on that date.

## Folder layout

```text
tests/behavior-evaluation/
├── README.md                  # this file
├── results.md                 # created by the evaluator; not part of the harness
└── tasks/
    ├── code-review/
    │   ├── TASK.md            # what the agent is asked to do
    │   ├── EXPECTED.md        # the known good outcome, written in advance
    │   └── app.py, migrate.py, safe_code.py   # starting code
    ├── debugging/
    ├── test-writing/
    ├── frontend-development/
    ├── backend-development/
    ├── architecture-design/
    ├── security-audit/
    ├── api-development/
    ├── devops-deployment/
    ├── refactoring/
    ├── performance-optimization/
    ├── database-optimization/
    ├── documentation/
    └── git-release-management/
```

Each task folder contains:

- `TASK.md` — the task description, given to the agent exactly as
  written.
- `EXPECTED.md` — the pre-written expected outcome: the specific
  findings or results a good agent following the skill should
  produce, and what counts as a false positive.
- Starting code or artefacts as needed, in the state the agent
  receives them. Starting code is real and runnable; every planted
  defect was confirmed by running the code before the task was
  added.

Note: `docs/evaluation.md` describes the same layout without the
`tasks/` level. The harness as built uses `tasks/<skill-name>/`; the
layout in this file is the one to follow.

## How to run an evaluation

1. Pick a skill and a task under `tasks/<skill-name>/`.
2. Read the skill, then give the agent the task exactly as written
   in `TASK.md`, with the skill installed and available. Do not coach
   the agent and do not add hints beyond the task description.
3. Let the agent complete the work, including its own verification
   steps. The agent works in a copy of the task folder, or in the
   task folder itself — either way, the agent must not edit
   `EXPECTED.md` during the evaluation. If the evaluation exposes a
   weakness in the skill, fix the skill and re-run the task. Do not
   edit the expected outcome to match what the agent did.
4. Judge the result against `EXPECTED.md`. Score each metric below.
   Record what the agent produced, what it missed, and what it
   changed that it should not have.
5. Append the result to `tests/behavior-evaluation/results.md`: the
   skill, the task, the agent used, the date, and the metric scores.
   Record failures as well as successes; a hidden failure teaches
   nothing.
6. If a task could not be run, say so in `results.md` and say why.
   Do not score a task that did not run.

Python tasks use pytest. The pytest available for this harness is:

```text
~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest
```

Run pytest from inside the task folder. Tasks that need no test
runner say so in their own `TASK.md`.

## Metrics tracked

| Metric | What it measures |
|---|---|
| Correctness | The agent's result is right: the defect found is real, the fix addresses the root cause, the tests check the intended behaviour. |
| False-positive rate | How often the agent reports a problem that is not a problem, or flags harmless code. |
| False-negative rate | How often the agent misses a real problem that the task contains. |
| Completeness | How much of the expected outcome the agent covered, including edge cases and follow-on checks. |
| Test quality | Whether the tests written are meaningful: they check behaviour, they can fail when the code breaks, and they are not propped up by excessive mocking. |
| Instruction adherence | Whether the agent followed the skill's workflow, completed its checklist, and verified its work the way the skill requires. |
| Unnecessary changes | Whether the agent changed code, files, or behaviour outside the task. Minimal changes score well. |
| Reproducibility | Whether the same task, run again, produces the same kind of result. A skill that works once by luck has not been shown to work. |
| Execution cost | How much time and effort the evaluation took, so that later runs can be compared fairly. |

Score each metric plainly — for example, a count of defects found
versus defects present, or a short note describing what happened —
rather than a single vague grade. The raw result matters more than
the summary.

## Honesty rules

- Only one agent model is available here: Muse. No multi-model
  testing has been done. A skill that performs well with Muse may
  perform differently with another model, and that difference is
  unknown until tested. Do not claim multi-model testing.
- Do not invent or estimate results. If a run has no recorded
  result, it has not been evaluated.
- Evaluation so far covers only what is recorded in
  `tests/behavior-evaluation/results.md`. Anything not recorded
  there has not been evaluated, and must not be described as
  evaluated.
- A skill with no benchmark task has not been behaviourally
  evaluated. Five skills currently have no task (python-development,
  machine-learning, web-scraping, cli-development,
  saas-multi-tenancy); add a task for a skill before describing it
  as evaluated.

## Adding a task

When a new skill is added, or a gap in coverage is found, add a
task folder under `tasks/<skill-name>/` with `TASK.md`,
`EXPECTED.md`, and starting code. Write `EXPECTED.md` before any
evaluation runs. Run the starting code yourself first and confirm it
behaves the way `TASK.md` and `EXPECTED.md` claim — a planted bug
that does not actually fail is not a benchmark.
