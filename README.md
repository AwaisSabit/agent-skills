# Agent Skills

Three advanced skills for AI coding agents, in one repo. Each skill is a
playbook: an agent reads its `SKILL.md` and follows it step by step.

## The skills

| Skill | What it does |
|---|---|
| [code-review](skills/code-review/SKILL.md) | Review a code change for correctness, security, tests, performance, and style, and report findings by severity. |
| [debugging](skills/debugging/SKILL.md) | Reproduce a bug, isolate the cause, fix the root cause, and prove the fix with a regression test. |
| [test-writing](skills/test-writing/SKILL.md) | Write tests that check one behaviour each, cover the edge cases, and can actually fail when the code breaks. |

## How an agent uses a skill

1. Read the skill's `SKILL.md` from start to finish.
2. Follow the workflow section in order. Do not skip steps.
3. Complete the checklist before reporting done.
4. Verify the work the way the skill describes, and report the real result.

## Install

Copy a skill folder into your agent's skills directory. For example, to
install the code review skill into this workspace's custom skills folder:

```sh
cp -r skills/code-review ~/workspace/custom-skills/
```

## Validate

```sh
python3 scripts/validate-skills.py
```

The validator checks every skill: frontmatter with a name that matches the
folder and a description that says when to use it, the required sections
(When to use, workflow, checklist, example, anti-patterns), no placeholder
text, and every relative link pointing at a real file. It exits 0 when all
skills pass. A passing run looks like this:

```text
Checking skills in /home/hatch/workspace/30-day-plan/agent-skills/skills
  code-review: PASS
  debugging: PASS
  test-writing: PASS
All 3 skills passed.
```

## Scope

These skills cover how to review code, debug, and write tests. They do not
replace running the code, reading the error message, or checking a claim
against the real system. A skill improves the work; it does not guarantee
any particular result, and the agent must still verify its own output.
