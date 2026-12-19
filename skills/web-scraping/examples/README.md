# Web Scraping — Examples

One worked example, runnable with the standard library only. It
parses saved fixture pages, so it touches no website; in a real run
the pages arrive from polite, rate-limited fetching and are saved
before parsing, exactly as the skill describes.

## `extract_listings.py` — checkpoint, deduplicate, stay honest

Extracts food-outlet listings from `page1.html` and `page2.html`
with `html.parser`. One outlet appears on both pages, one has no
phone number, and one has no rating. Progress is checkpointed to
`checkpoint.json` after each page, written atomically via a
temporary file and replace.

Run it:

```text
$ python3 extract_listings.py
```

Expected output:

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

What it shows: five listings seen, four unique records stored, the
duplicate kept once. Missing fields read `Unknown` rather than a
guess. The second run resumes from the checkpoint and repeats no
work. The retry backoff schedule is computed as data so it can be
tested without sleeping; a real fetcher sleeps each delay, adds
jitter, and stops at the attempt limit.

The demo deletes any existing `checkpoint.json` first so the output
is the same on every run, and leaves the fresh checkpoint behind
for inspection. Delete it when you are done looking.
