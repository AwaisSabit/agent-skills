# Architecture-design examples

Monolith or microservices for a small online ordering system: the
worked example from the skill.

- `adr-001-ordering-system.md` — the decision record for a
  neighbourhood bakery's online ordering (120 orders a day, peak
  40 requests a minute, two developers): context, the two options
  (modular monolith versus four microservices), the decision, its
  consequences, and the review trigger.
- `arch_tradeoff.py` — the script that models the two options from
  the stated assumptions (hosting and ops time, in PKR and hours).
  Run `python3 arch_tradeoff.py` from this folder. Expected
  output:

  ```text
  $ python3 arch_tradeoff.py
orders per day: 120
peak requests per minute: 40
team size: 2 developers

option              hosting/mo   ops time/wk   ops cost/mo   failure blast radius
monolith                 3,500             2 h        16,000   whole shop down
microservices (4)       14,000            10 h        80,000   only the failed service down

microservices cost 4x the hosting
and 5x the weekly ops time,
for a peak load of 40 requests a minute that one small server handles.
  ```

The numbers are modelled from stated assumptions, not measured
load — the ADR says so.

Validate everything at once with `bash ../validate.sh` from the
skill folder.
