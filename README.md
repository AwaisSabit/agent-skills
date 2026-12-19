# Agent Skills

A collection of skills for AI coding agents. Each skill is a playbook: an
agent reads its `SKILL.md` and follows it step by step. The skills cover
the full software development lifecycle, from designing a system and
writing code to reviewing it, testing it, deploying it, and documenting
it.

A skill is a set of instructions, not a program. It guides an agent's
work; it does not run the work itself. The agent must still run the code,
read the real output, and check its own claims before reporting them.

## The skills

| Skill | What it does |
|---|---|
| [code-review](skills/code-review/SKILL.md) | Review a code change for correctness, security, tests, performance, and style, and report findings by severity. |
| [debugging](skills/debugging/SKILL.md) | Reproduce a bug, isolate the cause, fix the root cause, and prove the fix with a regression test. |
| [test-writing](skills/test-writing/SKILL.md) | Write tests that check one behaviour each, cover the edge cases, and can actually fail when the code breaks. |
| [frontend-development](skills/frontend-development/SKILL.md) | Build maintainable interfaces: component structure, state, responsive design, accessibility, and error and loading states. |
| [backend-development](skills/backend-development/SKILL.md) | Build reliable server-side systems: business logic, authentication, input validation, background jobs, caching, and logging. |
| [architecture-design](skills/architecture-design/SKILL.md) | Design scalable systems, compare the trade-offs, and record the decisions. |
| [security-audit](skills/security-audit/SKILL.md) | Identify security weaknesses: threat modelling, authentication, input validation, secrets, dependencies, and configuration. |
| [api-development](skills/api-development/SKILL.md) | Build consistent APIs: design, request validation, response shape, pagination, versioning, and error handling. |
| [devops-deployment](skills/devops-deployment/SKILL.md) | Improve delivery and operations: CI/CD, containers, deployment strategies, rollbacks, monitoring, and logging. |
| [refactoring](skills/refactoring/SKILL.md) | Improve existing code safely, in small steps, without changing its behaviour. |
| [performance-optimization](skills/performance-optimization/SKILL.md) | Improve application performance: find the bottleneck, measure before and after, and change only what the evidence points to. |
| [database-optimization](skills/database-optimization/SKILL.md) | Improve data access and schemas: query shape, indexes, migrations, and connection use. |
| [documentation](skills/documentation/SKILL.md) | Maintain useful technical documentation that matches the code it describes. |
| [git-release-management](skills/git-release-management/SKILL.md) | Improve collaboration and releases: branching, code review, versioning, and release notes. |
| [python-development](skills/python-development/SKILL.md) | Write idiomatic modern Python: project layout, typing and dataclasses, error handling, packaging, and everyday performance habits. |
| [machine-learning](skills/machine-learning/SKILL.md) | Build and evaluate models honestly: framing, train/test discipline, leakage traps, baselines, and held-out metrics. |
| [web-scraping](skills/web-scraping/SKILL.md) | Collect data from websites politely: permission and rate limits, parsing, checkpointing, deduplication, and verified fields. |
| [cli-development](skills/cli-development/SKILL.md) | Build command-line tools that compose: argument design, exit codes, stdout and stderr discipline, and CLI testing. |
| [saas-multi-tenancy](skills/saas-multi-tenancy/SKILL.md) | Design multi-tenant SaaS: tenant isolation, plan entitlements, scoped data access, onboarding, and audit logging. |

## Install

Copy a skill folder into your agent's skills directory. For example, to
install the code review skill into this workspace's custom skills folder:

```sh
cp -r skills/code-review ~/workspace/custom-skills/
```

Repeat for each skill you want, or copy the whole `skills/` directory.
Each skill is self-contained: its `SKILL.md` plus its `references/`
and `examples/` folders and its `validate.sh`.

## How an agent uses a skill

1. Read the skill's `SKILL.md` from start to finish.
2. Follow the workflow section in order. Do not skip steps. Scale the
   depth to the task: a small fix does not need a full architecture
   investigation, and a security-sensitive change deserves more
   verification.
3. Complete the checklist before reporting done.
4. Verify the work the way the skill describes, and report the real
   result. State what was actually run and what it actually showed.
   Never claim a test passed unless it was executed.

Example: asked to review a pull request, an agent using
`code-review` reads `skills/code-review/SKILL.md`, works through the
review passes, records each finding with severity, file, evidence and
impact, and reports only what it checked. Asked to fix a failing test,
an agent using `debugging` reproduces the failure first, forms a
hypothesis, checks it against the evidence, fixes the root cause, and
adds a regression test before reporting the fix.

## Supported agents

Tested with Muse, in this workspace. Other agents are untested. This
repository does not claim compatibility with any other agent, and skills
may behave differently elsewhere. See
[docs/compatibility.md](docs/compatibility.md) for the full picture,
including installation methods, skill discovery, and what has not been
checked.

## Validate

```sh
python3 scripts/validate-skills.py
```

The validator checks every skill: frontmatter with a name that matches
the folder and a description that says when to use it, the required
sections (When to use, workflow, checklist, example, anti-patterns),
no placeholder text, and every relative link pointing at a real file.
It exits 0 when all skills pass.

## Contribute

See [docs/contributing.md](docs/contributing.md) for how to add a new
skill or change an existing one, including file layout, commit-message
rules, and maintenance guidelines. Authors of new skills should also
read [docs/skill-authoring.md](docs/skill-authoring.md), which sets out
the quality standards and the standard `SKILL.md` structure.

## Compatibility

See [docs/compatibility.md](docs/compatibility.md). In short: Muse is
the only agent environment tested here. Claims of wider compatibility
would need testing that has not been done.

## Behavioural evaluation

Skills are evaluated against realistic tasks, not just checked for
valid Markdown. See [docs/evaluation.md](docs/evaluation.md) for how
evaluation works, how to run one, and the metrics tracked. Results so
far are recorded in
[tests/behavior-evaluation/results.md](tests/behavior-evaluation/results.md).

## Known limitations

- Skills are playbooks, not programs. They improve an agent's work;
  they do not guarantee any particular result.
- A skill cannot make an agent correct by itself. The agent must still
  verify its own output against the real code, the real tests, and the
  real system.
- A skill's worked examples were verified by running the code they
  show. They are examples, not proof that the skill works in every
  project.
- Skills are written in plain English and assume the agent can read the
  project it works on. They do not assume a particular language,
  framework, or tool; where a skill names one, it names it as an
  example, not a requirement.
- Only Muse has been tested with these skills. Behaviour with other
  agents is unknown.
- Behavioural evaluation so far covers only what is recorded in
  [tests/behavior-evaluation/results.md](tests/behavior-evaluation/results.md).
  It does not cover every skill, every language, or every kind of
  project.

## Versioning

Releases follow semantic versioning: the version number rises with the
size of the change, and breaking changes raise the major version. The
current version lives in [VERSION](VERSION), and each release is
described in [CHANGELOG.md](CHANGELOG.md). A release is a tagged
version of the whole collection, not of a single skill.

## Further reading

- [improvement.md](improvement.md) — the improvement plan this
  collection is being built against.
- [docs/skill-authoring.md](docs/skill-authoring.md) — quality
  standards and the authoring checklist for new skills.
- [docs/evaluation.md](docs/evaluation.md) — how skills are evaluated
  against realistic tasks.
- [LICENSE](LICENSE) — licence terms.
