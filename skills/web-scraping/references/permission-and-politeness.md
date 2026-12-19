# Permission and Politeness

A scraper is a guest on someone else's server. Permission and rate
are decided before the first request, not negotiated after a block.

## Check permission first

- **`robots.txt`** states which paths automated agents may fetch
  and, sometimes, a crawl delay. Read it for the exact paths you
  plan to fetch, not just the homepage.
- **Terms of service** may forbid automated collection outright, or
  allow it for some uses. If the terms forbid it, stop. "The data
  is public" is not the same as "collection is permitted".
- **Official API or export**: check before scraping. An API is
  permitted by design, usually faster, and stable in ways HTML is
  not. Scraping a site that offers the same data by API is wasted
  effort and needless load.
- **Personal data**: names, phone numbers, and addresses of private
  individuals carry legal and ethical weight beyond the site's
  terms. Collect the minimum the purpose needs, and be able to say
  why each field is collected.

## Identify yourself

- Send a user-agent that names the collector and, where possible, a
  contact. A site operator who can see who is fetching and why is
  far more likely to allow it than one staring at a spoofed browser
  string.
- Never impersonate a browser to slip past bot protection. If the
  site blocks honest agents, that is the answer.

## Rate is a courtesy with numbers

- Default to sequential requests with a delay between them. One
  request at a time, spaced out, is invisible next to normal
  traffic on most sites.
- Honour a published crawl delay or rate limit exactly; it is the
  site's stated capacity for guests.
- Cache aggressively: a page fetched once is parsed from the saved
  copy forever after. Re-fetching to fix your parser is load the
  site pays for your bug.
- Fetch only the fields and pages the purpose needs. A dataset that
  needs names and areas does not need every photo on the site.
- Prefer off-peak hours for large runs against small sites, and
  keep total volume proportionate: thousands of pages from a small
  business site is a burden even at a polite rate.

## When the site says no

A 403, a 429 that persists after slowing down, a robots.txt change,
or a direct request to stop all mean stop. Record what happened in
the run report, keep the data already collected under the earlier
permission, and do not route around the refusal with new
identities, addresses, or tools.
