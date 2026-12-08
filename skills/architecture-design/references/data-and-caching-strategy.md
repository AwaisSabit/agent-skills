# Data and caching strategy

The full data and caching rules behind Step 7 of the architecture-design skill.

- Choose the data store from the data shape and the access pattern,
  not from fashion. A relational store fits related records with
  strong consistency; a cache fits reads that repeat.
- Decide what must be consistent now and what may be eventually
  consistent. Write the rule down: "the order and the payment agree
  at all times; the menu cache may lag by five minutes."
- Caching strategy: what is cached, under which key, for how long,
  and what invalidates it. A cache with no invalidation rule is a
  stale value waiting to happen.
- A queue decouples work in time: the caller returns fast and the
  work happens later. Use one where the work is slow, unreliable,
  or does not need an immediate answer — not as a default for every
  call between two parts of the system.
- Plan for growth: what happens when the data grows ten times, and
  which part breaks first.
