# Contributing

How to add a new skill or change an existing one. Read this before
opening a pull request.

## File layout

The repository is laid out like this:

```text
agent-skills/
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md
│       ├── references/      # supporting detail, only when needed
│       └── scripts/         # helper scripts, only when needed
├── tests/
│   ├── skill-validation/
│   ├── structure-validation/
│   └── behavior-evaluation/
├── docs/
│   ├── contributing.md
│   ├── skill-authoring.md
│   ├── compatibility.md
│   └── evaluation.md
├── scripts/
│   └── validate-skills.py
├── improvement.md
├── VERSION
├── CHANGELOG.md
├── README.md
└── LICENSE
```

Rules for the layout:

- One skill per folder under `skills/`. The folder name is the skill
  name, in lowercase with hyphens, and it must match the `name` in the
  skill's frontmatter.
- `SKILL.md` is the skill. Everything an agent needs to use the skill
  lives in it, or in files it links to inside the same skill folder.
- `references/` holds supporting detail that would make `SKILL.md`
  too long: checklists, language-specific notes, worked examples.
  Keep it small. A reference file that nothing links to should be
  removed.
- `scripts/` holds helper scripts the skill itself calls for, such as
  a checker or a formatter. Scripts must be reviewed before they are
  added, must not need network access unless the skill says so, and
  must not expose secrets or run destructive operations without
  explicit confirmation.
- Do not add files outside this layout. Do not add a file that the
  README, the docs, or a skill links to unless the file exists.

## Adding a new skill

1. Check that the skill does not already exist under a different name.
   Read the existing skills first; a new skill should cover work the
   collection does not already cover.
2. Create `skills/<skill-name>/` and write `SKILL.md` following
   [docs/skill-authoring.md](skill-authoring.md): the standard
   structure, the quality standards, and the Definition of Done
   checklist. Every item on that checklist must hold before the skill
   is proposed.
3. Add the skill to the table in [README.md](../README.md), with a
   one-line purpose, and keep the table in alphabetical order.
4. Add a worked example whose code was actually run. Do not write an
   example from memory and claim it was verified.
5. If the skill needs realistic-task evaluation, add benchmark tasks
   under `tests/behavior-evaluation/` as described in
   [docs/evaluation.md](evaluation.md). At minimum, record what was
   evaluated and what the result was.
6. Run the validator (see below) and fix every failure before
   proposing the change.

## Changing an existing skill

- Change the skill in its own folder only. Do not rename a skill
  folder; renaming breaks every link and every installation that
  points at it.
- Keep the change small and focused. One change, one purpose. Do not
  bundle an unrelated rewrite into a fix.
- Keep the examples runnable. If you change an example, re-run it.
  If you change a command, run the command. Do not describe a result
  you did not see.
- Keep the skill's scope. If a change would turn the skill into a
  different skill, propose a new skill instead.
- Update the README table, the docs, and any cross-links that the
  change affects. A changed section name breaks links that point at
  it; check them.
- Update [CHANGELOG.md](../CHANGELOG.md) with a short entry
  describing the change.
- Run the validator and fix every failure.

## Commit-message rules

- Plain English, written as a normal sentence. Describe what changed
  and why, not how you felt about it.
- No prefixes. No `feat:`, `fix:`, `docs:`, or similar tags.
- No day numbers. Progress is recorded in the change log and the
  commit history, not in a numbered sequence.
- One change per commit. A commit that does two unrelated things is
  two commits.
- Good: `Add accessibility checks to the frontend development skill`.
- Bad: `feat: misc updates` — it has a prefix and says nothing about
  what changed.

## Running the validator

```sh
python3 scripts/validate-skills.py
```

Exit 0 means every skill passed. The validator checks frontmatter,
required sections, placeholder text, and internal links. A change
that fails validation is not ready to be proposed, even if the text
reads well.

## Maintenance guidelines

- **Keep examples runnable.** Every code example in a skill was
  verified by running it. When an example changes, run it again. When
  a language version, framework version, or command changes, check
  every example that uses it.
- **Keep cross-links valid.** After any rename, move, or section
  change, run the validator and follow every link you touched. Links
  between the README, the docs, and the skills must point at files
  that exist.
- **Keep the validator honest.** If a new skill needs a check the
  validator does not do, add the check to
  `scripts/validate-skills.py` rather than relying on manual review.
- **Keep limitations documented.** When a skill cannot do something,
  or when a claim in a skill turns out to be wrong, fix the skill
  text. Do not leave a known wrong claim in place.
- **Keep the collection small on purpose.** A larger collection is
  not automatically a better one. A new skill earns its place by
  covering work the existing skills do not, and by passing the
  Definition of Done in [docs/skill-authoring.md](skill-authoring.md).
- **Keep versions and the change log current.** A release changes
  [VERSION](../VERSION) and adds an entry to
  [CHANGELOG.md](../CHANGELOG.md). See the versioning policy in
  [README.md](../README.md).
- **Review scripts before they run.** Any script in a skill folder is
  code that an agent may execute. Review it as code: check what it
  reads, what it writes, and what it sends anywhere. Keep
  dependencies minimal.
