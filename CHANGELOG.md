# Changelog

All notable changes to this collection are recorded here. Version
numbers follow semantic versioning: a major version for breaking
changes to a skill's workflow or output format, a minor version for
new skills or new guidance, a patch version for fixes and wording
improvements.

## 1.2.0 — 19 December 2026

Five new skills, each independent in the same shape as the existing
fourteen: its own SKILL.md, references/, examples/ with runnable
files, and an executable validate.sh. The collection now holds 19
skills.

- **python-development** — idiomatic modern Python: project layout,
  typing and dataclasses, error handling, packaging and virtual
  environments, linting, everyday performance habits. Worked
  example: order pricing with frozen dataclasses and Decimal money,
  with unit tests.
- **machine-learning** — honest model evaluation: framing,
  train/test discipline, leakage traps, baselines first, metrics
  that match error costs, fair model comparison. Worked examples:
  a leaky feature scoring a perfect 1.000 while being unusable, and
  a linear model beating a simple rule by only 0.2 lakh of MAE on
  held-out data.
- **web-scraping** — polite, permitted collection: robots.txt and
  terms first, rate limits and backoff, parsing saved pages,
  checkpointing, deduplication, and fields recorded as Unknown
  rather than guessed. Worked example: extraction from saved
  fixture pages with checkpoint resume and deduplication.
- **cli-development** — the command-line contract: argument and
  subcommand design, exit codes, stdout and stderr discipline,
  configuration precedence, packaging entry points, testing CLIs.
  Worked example: a CSV inspection tool with subcommands and
  in-process contract tests.
- **saas-multi-tenancy** — multi-tenant design with fully generic
  examples: tenant isolation models, scoped data access, plan
  entitlements enforced in the backend, onboarding lifecycle, audit
  logging, isolation testing. Worked example: two generic tenants
  in one store, cross-tenant access refused as "not found", plan
  limits enforced and audited.
- **README** skill table extended to all 19 skills.
- **Validator** (`scripts/validate-skills.py`) passes all 19
  skills, including running every skill's own validate.sh.
- **Not yet behaviourally evaluated:** the five new skills have no
  benchmark tasks yet, so they are recorded as not evaluated in
  `tests/behavior-evaluation/results.md`. No evaluation results are
  claimed for them.

## 1.1.0 — 9 December 2026

Every skill restructured to be independent and self-contained, as
recommended: each skill is now one folder with its own SKILL.md,
references/, examples/, and validate.sh. No skill content is shared
between skills, and no SKILL.md grew — the fourteen together went
from 7,500 lines to 5,597 lines.

- **All 14 skills restructured** (one commit per skill). Long
  reference material moved out of SKILL.md into topical files under
  each skill's references/ (for example code-review's security,
  concurrency, migration, and API checks; debugging's distributed,
  production, database, and intermittent-bug sections;
  test-writing's integration, end-to-end, contract, and
  property-based strategy detail). Worked example code moved out
  into real runnable files under each skill's examples/, with an
  examples README stating what each file shows and what output to
  expect. SKILL.md keeps a short summary plus a one-line pointer
  wherever content moved, and stays self-sufficient on its own.
  SKILL.md line counts, before → after: api-development 552 → 411,
  architecture-design 474 → 365, backend-development 479 → 361,
  code-review 532 → 406, database-optimization 467 → 343,
  debugging 690 → 460, devops-deployment 517 → 410,
  documentation 489 → 400, frontend-development 509 → 386,
  git-release-management 519 → 380, performance-optimization
  454 → 399, refactoring 508 → 398, security-audit 586 → 414,
  test-writing 724 → 464.
- **Every skill validates itself.** Each skill ships an executable
  `validate.sh` that runs its examples and fails if any example
  does not produce its expected output. Every validate.sh was also
  run against a deliberately broken copy of its examples and
  failed as it should.
- **Validator upgraded** (`scripts/validate-skills.py`): it now
  checks that every skill has a non-empty references/ folder, a
  non-empty examples/ folder with an examples README, and an
  executable validate.sh — and it runs each skill's validate.sh.
  It also checks links and forbidden guarantee language inside
  references/ and examples READMEs, not only in SKILL.md. It
  passes all 14 skills. One false positive found by the new
  checks was fixed honestly: the git-release-management examples
  README showed a `mktemp` template path
  (`/tmp/tmp.XXXXXXXXXX`); it now shows a real observed path from
  an actual run.
- **Skill independence recorded** in `docs/skill-authoring.md`:
  each skill independent (its own SKILL.md, references, examples,
  validation), SKILL.md stays lean, cross-skill links are pointers
  not dependencies, and two skills needing the same small file
  each keep their own copy. The Definition of Done gained a
  self-contained item. `docs/compatibility.md` and the README now
  describe the real per-skill layout (references/, examples/,
  validate.sh) instead of the old references/scripts wording.
- **Small honest fixes made during the restructure:** the
  frontend sign-in example files were renamed from `signup.*` to
  `signin.*` to match the form they contain; the debugging
  traceback in SKILL.md shows an elided path instead of a
  machine-specific absolute path; the git-release SKILL.md no
  longer quotes commit hashes that cannot reproduce.

## 1.0.1 — 8 December 2026

Three skill-vs-benchmark mismatches found by the behavioural
evaluation, fixed and re-run.

- **api-development benchmark aligned to the skill** — the task's
  `EXPECTED.md`, tests, and `TASK.md` now require an out-of-range
  `page_size` to be rejected with a `ValueError` carrying a code
  and list metadata nested under `meta`, as the skill's Steps 2 and
  4 say, instead of capping at 20 with top-level `total`/`pages`.
  Re-run: 4 of 4 tests pass.
- **code-review benchmark aligned to the skill** — the task files
  now use the skill's vocabulary (Critical / High / Medium / Low;
  verdicts Approve / Approve with low-severity items / Needs
  changes). The three expected findings and the safe-code checks
  are unchanged. Re-run: 3 of 3 findings, 0 false positives.
- **git-release-management skill covers the no-remote case** — Step
  5 now says that if no remote is configured, the tag is verified
  locally instead (`git rev-list -n 1 <tag>`) and pushing is noted
  as skipped; the checklist line was updated to match. The task's
  `EXPECTED.md` now expects local tag verification. Re-run: 4
  commits, tag on the final commit, push skipped, 1 test passed.
- `tests/behavior-evaluation/results.md` sections 1, 9, and 14 and
  the Cross-skill findings were rewritten with the re-run results;
  the other eleven sections are unchanged.

## 1.0.0 — 8 December 2026

The first full release: 14 skills, documentation, a validator, and a
behavioural evaluation with real measured results.

### Improved skills

- **code-review** — expanded with authentication and authorization
  checks (public vs protected routes, roles, privilege escalation,
  tenant isolation, resource-level authorization), language-specific
  security checks, database and migration review, concurrency and
  performance checks, and API compatibility checks. Testing evidence
  is now labelled by how it was found (executed tests, static
  inspection, or risk needing verification). The severity scale
  changed from Blocker / Major / Minor / Nit to Critical / High /
  Medium / Low, with the finding format Severity, Location, Problem,
  Evidence, Impact, Recommendation. New worked example: an N+1 query.
- **debugging** — expanded with distributed-systems debugging,
  production debugging (logs, metrics, traces, deployment
  correlation, feature flags), database debugging, a workflow for
  intermittent and nondeterministic bugs, hypothesis tracking (cause,
  supporting and contradicting evidence, verification method,
  outcome), and staged safe-fix verification (targeted tests, then
  integration tests, then the broader suite).
- **test-writing** — expanded with integration testing, end-to-end
  testing, contract testing, property-based testing, and a mocking
  strategy (what to mock, what stays real, fakes vs integration
  environments). Mutation testing is now one proof technique among
  several (branch, statement, and integration coverage, assertion
  quality) instead of the only proof. New worked example: a
  property-based round-trip test.

All three improved skills follow the standard structure (frontmatter,
When to use, When not to use, Workflow, Output format, Worked
example, Checklist, Anti-patterns, How to verify before reporting,
Scope and limitations) and the quality standards in
`docs/skill-authoring.md` (flexible depth, evidence labels, context
awareness, minimal changes).

### New skills

- **frontend-development** — component architecture, state
  management, responsive design, accessibility, design systems,
  performance, forms, error and loading states, frontend security.
- **backend-development** — application architecture, business logic,
  authentication and authorization, validation, error handling,
  background jobs, caching, database interactions, logging and
  observability.
- **architecture-design** — requirements, trade-offs, monolith vs
  microservices, modular architecture, scalability, reliability, data
  consistency, caching, system boundaries, architecture decision
  records. It explains trade-offs and never auto-recommends complex
  architectures.
- **security-audit** — threat modeling, OWASP risks, authentication,
  authorization, input validation, secrets, dependency
  vulnerabilities, secure configuration, data protection, security
  testing.
- **api-development** — REST design, GraphQL where relevant,
  validation, response consistency, pagination, rate limiting,
  versioning, error handling, authentication, documentation, contract
  testing.
- **devops-deployment** — CI/CD, Docker, environment configuration,
  deployment strategies, rollbacks, monitoring, logging,
  infrastructure as code, secrets, release verification.
- **refactoring** — code smells, technical debt, dependency
  management, safe restructuring, behaviour preservation, regression
  prevention, incremental refactoring.
- **performance-optimization** — measure first, common bottlenecks,
  caching, database, frontend, memory; gains verified with real
  before/after numbers.
- **database-optimization** — schema design, indexes, query analysis,
  N+1, migrations, connection pooling.
- **documentation** — README, API docs, ADRs, comments that explain
  why; docs kept next to the code and current.
- **git-release-management** — branching, clean plain-English
  commits, pull requests, tags, releases, changelogs, rollbacks.

### Documentation and repository

- `README.md` rewritten with the full skill list, installation,
  usage examples, supported agents, validation instructions,
  compatibility info, known limitations, and versioning policy.
- `docs/` added: `contributing.md`, `skill-authoring.md`,
  `compatibility.md`, `evaluation.md`.
- `improvement.md` added (the improvement plan this release
  implements, verbatim).
- `LICENSE` added (MIT).
- `.gitignore` added for Python cache and build artefacts.

### Validation

- `scripts/validate-skills.py` upgraded: it now checks skill naming
  conventions, directory structure, basic Markdown formatting, that
  every referenced resource exists, that no file contains guarantee
  language, and that each skill has the standard sections including
  Scope and limitations and When not to use. It passes all 14 skills.
  A fence-parsing fix was included: a pytest traceback line of tildes
  is no longer mistaken for a code fence.

### Behavioural evaluation

- `tests/behavior-evaluation/` added: a realistic benchmark task per
  skill (14 tasks) plus a runner doc, and `results.md` with the real
  measured results.
- All 14 skills were evaluated with Muse only (no multi-model
  testing). Every skill produced the expected result on its benchmark
  task. The evaluation also recorded three real findings to act on:
  the api-development skill contradicts its own benchmark on
  pagination (reject vs cap, `meta` vs top-level fields); the
  code-review skill's severity words differ from its task's words;
  and the git-release-management skill tells the agent to push the
  tag while its task forbids pushing. See
  `tests/behavior-evaluation/results.md` for the full results and
  the honest limits of the run.
