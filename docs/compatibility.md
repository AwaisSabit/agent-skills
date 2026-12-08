# Compatibility

What this collection has actually been tested with, and what it has
not. This page is deliberately honest: a compatibility claim is only
made where testing backs it up.

## Supported agents

| Agent | Status |
|---|---|
| Muse | Tested in this workspace. Skills install, are discovered, and behave as described here. |
| Every other agent | Untested. No claim is made about any other agent. |

Muse is the only agent environment available in this workspace, and
it is the only one these skills have been run with. Behaviour with
another agent — how it discovers skills, how it follows instructions,
how it handles frontmatter, references, or scripts — is unknown until
someone tests it.

Do not assume a skill works with an agent that has not been tested.
Do not describe the collection as compatible with agents in general.
A claim of universal compatibility requires testing that has not been
done.

## Installation methods

The only installation method checked here is copying a skill folder
into the agent's skills directory:

```sh
cp -r skills/code-review ~/workspace/custom-skills/
```

For Muse in this workspace, the skills directory is
`~/workspace/custom-skills/`. Other agents may use a different
directory, a different layout, or a package manager. Those methods
have not been checked, so they are not documented here as working.
If you test an installation method with another agent, record the
exact steps and the result, and update this page with the outcome —
including any failure.

A skill is self-contained: its `SKILL.md` plus its `references/` and
`examples/` folders and its `validate.sh`. Nothing outside the skill
folder is needed for the skill to work.

## Skill discovery behaviour

An agent finds a skill by the `description` in the skill's
frontmatter. The description must say when to use the skill, in plain
words that match the task an agent is given. For example, the
`code-review` skill's description says it is for reviewing a code
change for correctness, security, tests, and performance.

How discovery works depends on the agent. In Muse, installed skills
are matched against the task by their frontmatter description. Other
agents may match differently — by name, by keyword, by a registry, or
not at all. That behaviour is untested outside Muse, so this page
does not describe it.

If a skill is not discovered, the likely causes are: the description
does not match the task's wording, the skill is not installed in the
directory the agent reads, or the agent does not support skills in
this format. Check those three before assuming the skill itself is
broken.

## Differences an agent may hit

Different agents may differ in ways that change how a skill behaves:

- **Instruction following.** Some agents follow ordered steps
  closely; others summarise or reorder them. A skill written as a
  strict sequence may be followed loosely.
- **Tool access.** A skill that tells the agent to run tests,
  read files, or execute commands assumes the agent can do those
  things. An agent without that access cannot follow those steps.
- **Frontmatter handling.** An agent that ignores frontmatter will
  not discover skills by description.
- **File layout.** An agent that expects a different layout — a
  different file name, a registry entry, or a manifest — may not
  see these skills at all.
- **Output formats.** An agent may not reproduce the output shape
  a skill asks for, even when it follows the workflow.

None of these differences have been measured. They are listed here so
that anyone testing another agent knows what to watch for, not as
findings.

## Unsupported features

Only what was actually checked is listed here:

- **Other agents.** No other agent has been tested. Support for any
  of them is neither confirmed nor denied — it is unknown.
- **Other installation methods.** Only copying a skill folder into
  the agent's skills directory has been checked. Package-manager
  installs, registry installs, and remote loading have not been
  checked.
- **Skills as programs.** These skills are instruction files, not
  executables. They do not run code on their own, and they do not
  add features to an agent that the agent does not already have.

Do not invent support for a feature, agent, or method that is not
listed above as checked. If you test something new, record the
result in this page and in
[tests/behavior-evaluation/results.md](../tests/behavior-evaluation/results.md),
whether it worked or not.

## Adding a compatibility result

When you test a new agent or a new installation method:

1. Record the agent name and version, the installation steps used,
   and the exact outcome.
2. Record which skills were tested and what happened for each.
3. Update the table at the top of this page.
4. Add the benchmark tasks and results to
   `tests/behavior-evaluation/` as described in
   [evaluation.md](evaluation.md).

A single successful run is a single data point, not proof of general
compatibility. Say what was tested, and do not extend the claim
beyond it.
