# Fetching and Retries

Fetching is the part that touches the site, so it is the part that
must be boring: sequential, spaced, patient with errors, and quick
to stop when told.

## The fetch loop

- One request at a time by default. Concurrency only within limits
  the site publishes, and never to outrun a rate limit.
- A delay between requests, sized to the site: a published crawl
  delay if there is one, otherwise a second or more for ordinary
  sites, more for small ones.
- A timeout on every request, so one hung connection cannot stall
  the run forever.
- Save the raw response — body, status, final URL, fetch time —
  before parsing. The saved page is the evidence every record
  traces back to.

## Retries with backoff

Transient failures happen: a dropped connection, a 500, a slow
page. Retry a bounded number of times with exponential backoff and
jitter, so retries do not arrive in a synchronised burst:

```text
delay before retry i: min(base * 2^i, cap), plus random jitter
attempts: 4 or 5 at most, then record the failure and move on
```

The worked example computes the schedule as data —
`[1.0, 2.0, 4.0, 8.0, 16.0]` seconds — so it can be tested without
sleeping. A real fetcher sleeps each delay, adds jitter, and stops
at the attempt limit.

## Reading status codes

- **200**: save and parse.
- **301/302**: follow to the final URL and record it; a redirect
  chain that loops is a failure to record, not to chase forever.
- **404**: the page is gone. Record it and move on; retrying will
  not resurrect it.
- **403**: the site refuses. Stop or slow to the published rate and
  re-check permission. Never evade.
- **429**: too many requests. Honour `Retry-After` if present,
  otherwise back off hard and reduce the rate for the rest of the
  run. Repeated 429s mean the rate is wrong, full stop.
- **5xx**: transient server trouble. Backoff and bounded retries;
  a site returning 5xx under your load may be struggling because of
  it — slow down.

## Failures are data

Record every failure with its URL, status, and attempt count. The
run report states pages fetched, pages failed, and why. A dataset
with silent holes looks complete and is not; a dataset with named
gaps can be used honestly.
