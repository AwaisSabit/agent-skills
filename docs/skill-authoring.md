# Skill Authoring Guide

How to write a skill for this collection. A skill is a playbook: plain
English instructions an agent reads and follows. It is not a program,
and it cannot make an agent correct on its own. Write it so that a
careful agent, reading it for the first time, can do the work well.

## Skill independence

Each skill stands on its own. A skill is one folder with everything
it needs:

```text
skills/<name>/
  SKILL.md          — the workflow only, kept lean
  references/       — detailed reference material, split into topical files
  examples/         — the worked examples as real, runnable files
  validate.sh       — the skill's own validation
```

Rules:

- **SKILL.md stays lean.** It holds the workflow, the rules, the
  output format, the checklist, the anti-patterns, how to verify,
  and the scope and limitations. Long reference material lives in
  `references/`; worked example code lives in `examples/`. An agent
  reading only the SKILL.md can still do the job — the SKILL.md
  summarises what moved out and links to it with a one-line pointer.
- **Nothing is shared between skills except the central validator
  and the repo docs.** Do not split one skill's workflow across two
  folders. Do not put instructions a skill depends on in a central
  file. Do not turn the repository into one enormous instruction
  file.
- **Cross-skill links are pointers, not dependencies.** A skill may
  link to another skill (for example, code review pointing at
  debugging), but it must not require reading that skill to do its
  own job.
- **If two skills need the same small file, each keeps its own
  copy.** A shared file is a hidden dependency: changing it for one
  skill silently changes the other. A copy that drifts is a smaller
  risk than a shared file that couples two skills.
- **Every skill validates itself.** Its `validate.sh` runs its own
  examples and fails if any example does not produce its expected
  output. The central validator (`scripts/validate-skills.py`) runs
  every skill's `validate.sh` and checks the folder structure; it
  does not hold any skill's content.

## Standard SKILL.md structure

Every skill follows the same structure, in this order:

1. **Frontmatter.** `name` (matching the folder name) and
   `description` (saying when to use the skill). The description is
   how an agent finds the skill, so it must name the task clearly.
   Example: `Use when reviewing a code change for correctness,
   security, tests, and performance.`
2. **Title.** The skill name as a heading.
3. **When to use.** The situations the skill covers. Be specific
   about the trigger: the task, the artefact, the moment in the
   workflow.
4. **When not to use.** The situations the skill does not cover, and
   which skill (if any) fits instead. Saying what a skill is not for
   prevents more mistakes than a long workflow does.
5. **Workflow.** The ordered steps, with the checks and decisions
   the agent must make along the way. See the flexible-workflow
   standard below.
6. **Output format.** The shape of the result the agent should
   produce, with fields and an example. Formats should match the
   task; not every skill needs the same shape.
7. **Worked example.** A real, runnable example: the input, the
   steps taken, and the output. The example code lives in `examples/`
   as real files, with an `examples/README.md` saying what each file
   shows and what output to expect. SKILL.md shows a short version of
   the example — the key lines and the result — with a pointer to the
   full files. The example must have been verified by running the
   code it shows.
8. **Checklist.** The items the agent must complete before reporting
   done. Short, concrete, checkable.
9. **Anti-patterns.** The common mistakes: what not to do, and why.
10. **How to verify before reporting.** What the agent must run,
    read, or check before it claims the work is done — and how to
    report what could not be verified.
11. **Scope and limitations.** What the skill does not cover, what
    it cannot do, and where its guidance is uncertain. State these
    plainly.

## Quality standards

### Flexible workflows

Do not force the same workflow on every task. The depth of the work
should match the complexity and the risk:

- A small bug does not need a complete architecture investigation.
- A simple UI change does not require distributed-system analysis.
- A security-sensitive change deserves more extensive verification.

Write the workflow so the agent scales it: a short path for small,
low-risk work, and a fuller path when the change is large, touches
security or data, or affects a public interface. Name the conditions
that trigger the fuller path instead of leaving it to guesswork.

### Evidence requirements

Every skill must teach the agent to distinguish five kinds of
statement, and to label them as such in its output:

1. **Verified facts.** Confirmed by running code, reading the actual
   file, or observing the real system. State what was run and what
   it showed.
2. **Observations.** What the agent saw in the code or the output,
   without yet proving what it means.
3. **Hypotheses.** A suspected cause or explanation, stated as a
   guess, with the evidence for and against it and a way to check it.
4. **Recommendations.** What the agent suggests doing, and why. A
   recommendation is not a fact.
5. **Unverified assumptions.** Anything the agent took for granted
   without checking. These must be listed as assumptions, not stated
   as facts.

Agents must not fabricate test results, execution evidence, or
repository findings. A skill that lets an agent report a test as
passed without running it has failed this standard.

### Context awareness

A skill must tell the agent to inspect the project before acting:

- Existing project conventions and style.
- Framework and dependency versions.
- Existing architecture and module boundaries.
- Testing infrastructure and how tests are run.
- CI/CD configuration.
- Relevant documentation.

Do not assume a project uses a particular framework, language, or
tool. Where a skill names one, name it as an example and say what to
do when the project uses something else.

### Avoid unnecessary work

A skill must tell the agent to:

- Prefer minimal changes. Change what the task needs and nothing
  else.
- Avoid adding dependencies for a problem the project already solves.
- Avoid rewriting unrelated code, even when it looks imperfect.
- Preserve established project conventions.
- Ask for clarification when an essential requirement is ambiguous,
  rather than guessing and building the wrong thing.

### Consistent output formats

Give the output a predictable shape where it helps. For example, a
code review finding:

| Field | Description |
|---|---|
| Severity | Critical, High, Medium, Low |
| Location | File and line |
| Problem | What is wrong |
| Evidence | Why it is a valid finding |
| Impact | What could happen |
| Recommendation | How to fix it |

Not every skill needs the same format. The shape should match the
task, and the skill should show a filled-in example of it.

## Definition of Done — the authoring checklist

A skill is ready only when every item below holds. Check each one
before proposing the skill.

- [ ] **Metadata is valid.** Frontmatter has a `name` matching the
  folder and a `description` that says when to use the skill.
- [ ] **Instructions are clear and actionable.** A careful reader
  can follow them without guessing. Steps are ordered, concrete,
  and use plain English.
- [ ] **Workflow adapts to task complexity.** The skill scales its
  depth to the size and risk of the task, and says when to use the
  fuller path.
- [ ] **Recommendations are technically sound.** The advice is
  correct for the languages, frameworks, and situations it claims
  to cover. Nothing in the skill recommends a practice known to be
  wrong or unsafe.
- [ ] **Limitations are documented.** The Scope and limitations
  section says what the skill does not cover and where its guidance
  is uncertain.
- [ ] **Self-contained.** The skill's folder holds its SKILL.md,
  its references/, its examples/ with an examples README, and an
  executable validate.sh that passes. Nothing outside the folder is
  needed except the central validator and the repo docs.
- [ ] **References are valid.** Every link points at a real file or
  a real page, and every referenced file exists. Run the validator
  to check internal links.
- [ ] **Behaviour evaluated against realistic tasks.** The skill
  has been tried on at least one realistic task, as described in
  [evaluation.md](evaluation.md), and the result is recorded in
  `tests/behavior-evaluation/results.md`.
- [ ] **No fabricated execution or verification claims.** Every
  worked example was actually run. No text claims a test passed,
  a command succeeded, or a result was observed unless it really
  happened.
- [ ] **Compatibility checks passed.** The skill installs and is
  discovered the way [compatibility.md](compatibility.md)
  describes, in the one agent environment tested here. Anything
  untested is stated as untested, not claimed as working.

## Writing style

- Plain, direct English. Short sentences. One idea per sentence.
- Address the agent directly: "Run the tests" rather than "The
  tests should be run."
- No placeholder text. No unfinished markers or filler. If a section is
  not ready, the skill is not ready.
- No claims of perfection. Never write that a skill is accurate
  in every case, is free of limits, or suits all agents.
  Say what was checked, and say what was not.
