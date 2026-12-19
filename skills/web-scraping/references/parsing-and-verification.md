# Parsing and Verification

Parsing turns saved pages into records. Verification proves the
records say what the pages said. Both happen offline, on saved
copies, so neither costs the site another request.

## Parse with a real parser

- Use an HTML parser, never regular expressions over markup. Tags
  nest, attribute order varies, entities encode characters, and
  whitespace moves; a parser handles all four, a regex handles the
  page you tested on.
- Select by stable anchors first: element ids, `data-` attributes,
  semantic structure. Class names change in redesigns; ids and data
  attributes change less. When only classes exist, use them and
  record that fragility in the run report.
- Prefer structured data the page already carries — embedded JSON,
  microdata, a sitemap — over scraping presentation markup. It is
  the site's own statement of the record.
- Normalise deliberately: strip whitespace, decode entities, state
  the date and number formats you produce. Keep the raw value when
  normalisation could lose meaning.

## Record only what the page says

- Every field is copied from the page or marked `Unknown`. Missing
  phone, missing rating, missing price: `Unknown`, every time.
- Never infer: no guessing an area from a name, no copying a
  neighbouring record's field, no filling a rating from a review
  count. Inference presented as extraction contaminates the whole
  dataset, because a reader cannot tell which values are real.
- Never pad: counts are the counts. A run that found 4 unique
  records reports 4, not "about 5".
- Keep provenance: each record knows which saved page it came from
  and when that page was fetched.

## Verify before reporting

- **Sample check**: take a sample of records and compare every
  field against the saved page, by eye or by an independent parse.
  Include records with `Unknown` fields and confirm the page really
  lacks them.
- **Coverage counts**: for each field, how many records have it and
  how many are `Unknown`. Coverage is part of the result, not a
  footnote.
- **Shape checks**: ratings within their scale, phone numbers
  matching the expected pattern, no empty names. A value outside
  its shape usually means the parser grabbed the wrong element.
- **Reconciliation**: pages fetched, listings seen, duplicates
  skipped, and unique records stored must add up. If they do not,
  the parser or the dedupe key is wrong; find out which before
  reporting.
