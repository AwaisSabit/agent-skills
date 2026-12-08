# Caching

The full caching rules behind Step 7 of the backend-development skill.

- Cache only what is expensive to compute and safe to reuse. A cache
  entry needs a key, a value, and an expiry — a cache with no expiry
  is a stale value waiting to happen.
- The cache key must include everything the result depends on: the
  user, the tenant, the filters, the language. A key that collides
  between different inputs serves one user another user's data.
- Decide what happens when the underlying data changes: invalidate
  the entry, or accept a stated staleness window. Write the decision
  down next to the cache, not only in your head.
- Never cache a response that contains one user's private data under
  a key another user can reach.
- A cache is an optimisation, not a source of truth. If the cache is
  empty or down, the code must still work by reading the real data.
