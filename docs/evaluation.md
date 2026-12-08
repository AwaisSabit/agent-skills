# Behavioural Evaluation

Structural validation — checking that a `SKILL.md` is well formed —
is not enough. A skill can be valid Markdown and still produce poor
agent behaviour. Behavioural evaluation tests what an agent actually
does when it follows a skill, against realistic tasks.

## How behavioural evaluation works

For each skill, a set of realistic benchmark tasks is kept under
`tests/behavior-evaluation/`. Each task is a small, self-contained
engineering job with a known good outcome: a real defect to find, a
real bug to fix, or a real set of tests to write. The agent is given
the task and the skill, and its work is judged against the known
outcome.

Example tasks from the improvement plan:

- **Code review.** Find an actual authorization issue. Detect a
  breaking API change. Avoid reporting harmless code as a
  vulnerability. Identify a database migration risk.
- **Debugging.** Reproduce a failing test. Identify the actual root
  cause. Avoid introducing unrelated changes. Verify the regression
  fix.
- **Test writing.** Generate tests for edge cases. Detect
  inadequate assertions. Avoid excessive mocking. Write meaningful
  regression tests.

Each task is judged on the metrics below. A task that only checks
whether the agent finished is not a useful benchmark; the judgement
must look at what the agent produced and what it missed.

## Benchmark tasks

Benchmark tasks live under `tests/behavior-evaluation/tasks/`, one folder
per skill, for example:

```text
tests/behavior-evaluation/
├── tasks/
│   ├── code-review/
│   │   ├── TASK.md
│   │   ├── EXPECTED.md
│   │   └── app.py
│   ├── debugging/
│   │   ├── TASK.md
│   │   ├── EXPECTED.md
│   │   └── cart.py
│   └── test-writing/
│       ├── TASK.md
│       ├── EXPECTED.md
│       └── price.py
└── results.md
```

A benchmark task folder contains:

- The starting code or artefact, in the state the agent receives it.
- A short task description (`TASK.md`): what the agent is asked to do.
- The expected outcome (`EXPECTED.md`): what a good result looks like, written
  before the evaluation runs, so the judgement is not fitted to
  whatever the agent happened to produce.
- The recorded result: what the agent actually did, and the metric
  scores, written up in `results.md`.

New skills added to the collection should add at least one benchmark
task of their own. A skill with no benchmark task has not been
behaviourally evaluated, and that must be stated wherever the skill
is described as evaluated.

## How to run an evaluation

1. Pick a skill and a benchmark task under
   `tests/behavior-evaluation/tasks/<skill-name>/`.
2. Give the agent the task exactly as written, with the skill
   installed and available. Do not coach the agent or add hints
   beyond the task description.
3. Let the agent complete the work, including its own verification
   steps.
4. Judge the result against the expected outcome written in the
   task folder. Score each metric below. Record what the agent
   produced, what it missed, and what it changed that it should not
   have.
5. Append the result to `tests/behavior-evaluation/results.md`:
   the skill, the task, the agent used, the date, and the metric
   scores. Record failures as well as successes; a hidden failure
   teaches nothing.
6. If the evaluation exposes a weakness in the skill, fix the skill
   and re-run the task. Do not edit the expected outcome to match
   what the agent did.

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

## Honest limits of the evaluation so far

- Evaluation so far covers only what is recorded in
  [tests/behavior-evaluation/results.md](../tests/behavior-evaluation/results.md).
  Anything not recorded there has not been evaluated, and must not
  be described as evaluated.
- Only one agent model is available here: Muse. No multi-model
  testing has been done. A skill that performs well with Muse may
  perform differently with another model, and that difference is
  unknown until tested.
- Benchmark tasks are small and self-contained by design. They
  show how a skill behaves on a realistic task, not how it behaves
  on a large, messy, real-world codebase.
- A good evaluation result is evidence, not a promise. It shows the
  skill helped on that task, with that agent, on that date. It does
  not show the skill will help on every task.
