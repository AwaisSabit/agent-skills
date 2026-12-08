# Checking a Doc

A doc check has two parts, and neither replaces the other.

Mechanical checks — run a script like the one in the worked example:

- Every code sample in the doc parses in its language.
- Every relative link points at a file that exists.
- Every command in the setup steps runs from a clean checkout.
- Every example produces the output the doc claims.

Human check — read the doc as the intended reader:

- Follow the setup steps from a clean checkout, or ask someone else
  to. Fix every place they get stuck.
- Check that each example does what the text around it says it does.
- Check that nothing the reader needs is missing: a prerequisite, a
  version requirement, a permission, a setting.

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a check you ran, or a step you followed
  yourself.
- **Observation** — something you noticed in the doc or the code.
- **Hypothesis** — a suspected gap, stated as a guess until someone
  follows the doc and confirms it.
- **Recommendation** — what you advise changing, based on the facts.
- **Unverified assumption** — something you took for granted, such as
  "the reader knows this tool". Say it out loud so it can be
  challenged.

Never claim a doc was checked unless the checks actually ran, and never
present a hypothesis as a verified fact.
