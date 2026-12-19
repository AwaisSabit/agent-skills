---
name: web-scraping
description: Use when collecting data from websites — planning a scrape, fetching pages politely within rate limits, parsing HTML, checkpointing long runs, deduplicating records, or verifying extracted fields — to gather accurate, verifiable data without harming the site or inventing values.
---

# Web Scraping

Scraping is borrowing someone else's server to build your dataset.
Do it slowly, identify yourself honestly, respect the site's rules,
and record only what the page actually says. The two failure modes
are mirror images: hammering a site until it blocks you, and
producing a dataset full of confident guesses. A good scrape is
polite, resumable, deduplicated, and honest about what it does not
know.

## When to use

Use this skill when:

- Planning a data collection run against one or more websites.
- Fetching pages at any scale beyond a handful by hand.
- Parsing HTML or embedded JSON into structured records.
- A long run needs checkpointing so a failure does not lose work.
- Extracted records need deduplication or field verification.
- A scraper is being rate-limited or blocked and the approach needs
  rethinking — politely, not evasively.

## When not to use

Do not use this skill when:

- The site offers an official API or data export. Use it. An API is
  faster, stabler, and permitted by design.
- The data is behind a login you do not own, a paywall, or terms
  that forbid automated collection. That is not a scraping problem;
  it is a permission problem, and this skill does not solve it by
  evasion.
- The task is modelling or analysing data already collected. That is
  [the machine-learning skill](../machine-learning/SKILL.md) or plain
  analysis; this skill ends at a verified dataset.
- The task is testing your own website. Use your test suite and
  [the test-writing skill](../test-writing/SKILL.md), not a scraper
  pointed at yourself.
- One page, read once, by a human-scale request. Just read it; the
  machinery here is for repeated or large collection.

## Workflow

### Step 0 — Get oriented before fetching anything

Inspect the target and the rules before writing a fetcher:

- The site's `robots.txt` and terms of service: what automated
  access is allowed, at what rate, on which paths.
- Whether an official API, sitemap, or export exists. Check first;
  it changes the whole approach.
- The page structure: where the data lives, how pagination works,
  what a stable record identifier looks like, which fields are
  sometimes absent.
- The dataset's purpose: which fields are actually needed, how
  fresh they must be, and what accuracy the use demands.

If collection is disallowed, stop and say so. A smaller, permitted
dataset beats a larger one gathered against the site's rules.

### Step 1 — Set the depth to the scale and risk

Depth adapts to complexity and risk. Say which depth you chose and
why, in one sentence, at the top of the report.

- Small and low risk (tens of pages, a site that permits it):
  sequential fetching with a delay, parse, save, verify a sample.
- Ordinary collection (hundreds to thousands of pages, repeated
  runs): every step below — checkpointing, deduplication, retries
  with backoff, field verification, a run report.
- High risk (large scale, a small site that could be hurt by load,
  data people will act on): every step, plus a rate agreed with the
  site's published limits, a pilot run on a small slice reviewed
  before the full run, and a second verification pass over the
  output.

### Step 2 — Fetch politely

Sequential requests by default; concurrency only within limits the
site publishes, and never as a way around them. Send an honest
user-agent that identifies the collector. Space requests with a
delay, honour `Retry-After`, and back off exponentially on errors
instead of retrying immediately. A 429 or 403 is information: slow
down or stop, do not rotate identities to evade it. Full detail:
[references/permission-and-politeness.md](references/permission-and-politeness.md)
and [references/fetching-and-retries.md](references/fetching-and-retries.md).

### Step 3 — Separate fetching from parsing

Save the raw page, then parse the saved copy. Extraction logic can
then be tested and fixed without re-fetching, a parser bug does not
cost another pass over the site, and every record can be traced
back to the exact page it came from. Parse with a real HTML parser,
not regular expressions over markup. Full detail:
[references/parsing-and-verification.md](references/parsing-and-verification.md).

### Step 4 — Checkpoint every unit of work

A run that fetches for an hour and loses everything to one failure
was designed wrong. After each page or batch, persist progress —
which pages are done, which records are stored — atomically, so a
crash mid-write cannot corrupt the checkpoint. A resumed run skips
finished work instead of repeating it. Full detail:
[references/checkpointing-and-resume.md](references/checkpointing-and-resume.md).

### Step 5 — Deduplicate on a stable key

The same record appears on multiple pages, in overlapping searches,
and across resumed runs. Store by a stable identifier — the site's
own id where one exists, otherwise a normalised natural key — and
count duplicates skipped, so the report can state how many unique
records the run actually produced. Full detail:
[references/deduplication.md](references/deduplication.md).

### Step 6 — Record only what the page says

Every field is either copied from the page or marked `Unknown`.
Never infer a phone number, a rating, a price, or an address the
page did not state, and never pad counts to look complete. Verify
extracted fields against the saved page for a sample of records,
and report field coverage honestly: how many records have each
field, and how many are `Unknown`. Full detail:
[references/parsing-and-verification.md](references/parsing-and-verification.md).

### Step 7 — Report the run

State what was collected, from where, over what period, at what
rate, with what failures and gaps. Label every claim:

- **Verified fact** — a count from the stored data, a field checked
  against its saved page.
- **Observation** — something seen during the run, not yet checked.
- **Hypothesis** — a suspected cause of gaps or blocks, stated as a
  guess.
- **Recommendation** — what to do next, and why.
- **Unverified assumption** — something taken for granted, such as
  "the listing pages cover the whole city". Say it out loud; a
  scrape proves what it fetched, not what exists.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Task: <what was collected, from which site, for what purpose>
Depth: <small / ordinary / high risk, and why, in one sentence>
Permission: <robots.txt and terms checked; API considered; rate used>
Run: <pages fetched, duration, failures, retries, blocks>
Records: <unique records stored, duplicates skipped>
Coverage:
  - <field>: <count present> of <total>, rest Unknown
Evidence:
  - Verified fact: <count or field checked against its page>
  - Observation: <what was seen during the run>
  - Unverified assumption: <what was taken for granted>
Gaps: <what is missing and why, stated plainly>
Recommendation: <what to do next, if anything is left>
```

## Worked example

The worked example lives in [examples/](examples/README.md). It
parses two saved fixture pages with the standard library only, so
it runs anywhere and touches no website; in a real run the pages
arrive from the polite fetching in Step 2.

**Checkpoint, deduplicate, stay honest** —
[examples/extract_listings.py](examples/extract_listings.py)
extracts food-outlet listings from `page1.html` and `page2.html`.
One outlet appears on both pages; one has no phone; one has no
rating:

```text
page1.html: 3 listings on page, 3 new
page2.html: 2 listings on page, 1 new
unique listings stored: 4
  outlet-001 City Bakery | Gulberg | phone 0300-1111111 | rating 4.5
  outlet-002 Metro Cafe | Johar Town | phone Unknown | rating 4.1
  outlet-003 Spice House | DHA | phone 0321-2222222 | rating 4.8
  outlet-004 River View Dhaba | Ravi Road | phone 0333-3333333 | rating Unknown
second run (resume):
page1.html: already done, skipped
page2.html: already done, skipped
retry backoff schedule: [1.0, 2.0, 4.0, 8.0, 16.0]
```

Five listings were seen, four are unique, and the duplicate was
stored once. Missing fields read `Unknown`, not a guess. The second
run resumes from the checkpoint and repeats no work. The backoff
schedule is computed as data, so it can be tested without sleeping.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: robots.txt, terms, official API, page structure,
  and dataset purpose were checked before fetching.
- [ ] The depth was set to the scale and risk and stated in one
  sentence.
- [ ] Fetching was sequential or within published limits, with an
  honest user-agent, delays, and exponential backoff on errors.
- [ ] A 429 or 403 slowed or stopped the run; no identity rotation
  or other evasion was used.
- [ ] Raw pages were saved; parsing ran on saved copies and can be
  re-run without re-fetching.
- [ ] Progress was checkpointed atomically after each unit of work;
  a resumed run skips finished pages.
- [ ] Records are deduplicated on a stable key; duplicates skipped
  are counted and reported.
- [ ] Every field is copied from the page or marked `Unknown`;
  nothing was inferred or padded.
- [ ] A sample of records was verified field by field against the
  saved pages.
- [ ] Coverage per field, failures, and gaps are reported plainly.
- [ ] Every claim is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.

## Anti-patterns

- **Parallel fetching to go faster.** Ten simultaneous requests
  against a small site is a denial-of-service rehearsal. Sequential
  with a delay is the default; speed comes from checkpointing and
  not repeating work.
- **Evading blocks.** Rotating user-agents or addresses to get
  around a 429 or 403 converts a rate limit into a terms violation.
  Slow down, ask, or stop.
- **Parsing with regular expressions.** Markup nests, attributes
  reorder, and entities encode. A real parser survives all three;
  a regex survives until the first redesign.
- **Merging at the end.** Holding everything in memory and writing
  once at the finish loses the whole run to one failure. Checkpoint
  as you go.
- **Guessing missing fields.** An inferred phone number or rating
  looks complete and is wrong. `Unknown` is data; a guess is
  contamination.
- **Counting sightings as records.** Five listings seen across two
  pages may be four outlets. Report unique records, with duplicates
  skipped stated separately.
- **Claiming coverage the scrape cannot prove.** "All outlets in
  the city" requires evidence beyond the pages fetched. Report what
  was fetched and name the assumption.
- **Re-fetching to fix a parser.** If raw pages were saved, a parser
  fix costs no new requests. Re-fetching for it burdens the site for
  your bug.

## How to verify before reporting

- Re-run the parser over the saved pages and confirm the stored
  records reproduce exactly.
- Check a sample of records field by field against their saved
  pages, including records with `Unknown` fields — confirm the page
  really lacks the field.
- Confirm the unique count: stored records, duplicates skipped, and
  pages fetched reconcile with each other.
- Confirm the checkpoint resumes: interrupt or re-run and watch
  finished pages skip instead of repeat.
- Confirm the request rate and total volume stayed within what
  robots.txt, the terms, and the site's responses allowed.
- If part of the target could not be fetched or verified, report
  the gap instead of estimating around it.

## Scope and limitations

This skill covers permitted, polite collection: permission checks,
rate-limited fetching, parsing saved pages, checkpointing,
deduplication, and honest field reporting. It does not cover:

- Circumventing access controls, paywalls, logins, or bot
  protection. If a site says no, the answer is no.
- Browser automation for JavaScript-heavy pages. The fetching and
  parsing separation still applies, but driving a real browser is
  its own discipline with its own costs.
- Legal advice. Robots.txt and terms are checked here as an
  engineering courtesy and a risk signal; what the law permits in a
  given place is a question for a lawyer.
- Keeping data fresh. A scrape is a snapshot with a date; how often
  to re-collect, and how to detect changes, is a design decision
  for the dataset's owner.

The skill is written for someone who would rather hand over a
smaller dataset that is true than a larger one that is padded. It
does not make a site permit collection, and following it does not
by itself make data accurate — the verification steps still decide.

Back to the [skills list](../../README.md).
