# Deduplication

The same record surfaces again and again: on overlapping listing
pages, in neighbouring searches, across resumed runs. Deduplication
decides what counts as the same record, once, explicitly.

## Choose a stable key

- **The site's own identifier** is best: a listing id in the URL or
  a `data-id` attribute. It survives name changes and reordering.
- **A natural key** when no id exists: normalised name plus area,
  or phone number where present. Normalise before comparing —
  case, whitespace, and punctuation differences are not different
  records.
- State the key in the run report. "Deduplicated by listing id" and
  "deduplicated by name and area" are different datasets, and a
  reader deserves to know which one they have.

## Store once, count the skips

- First sighting wins, or latest sighting wins — choose, and say
  which. Latest wins suits data that updates; first wins suits an
  audit trail. Either is defensible; drifting between them is not.
- Count duplicates skipped and report the count. Sightings,
  duplicates, and unique records must reconcile: sightings minus
  duplicates equals unique records.
- A duplicate with different field values is a signal, not noise:
  the record changed, or the key is too weak and two records are
  colliding. Log collisions where fields disagree instead of
  silently overwriting.

## Near-duplicates

Same business, slightly different name; same listing, two areas.
Fuzzy matching can merge them, and can also merge two genuinely
different records that look alike. Apply fuzzy rules only with a
threshold you can state, log every merge it makes, and sample-check
the merges by eye. When in doubt, keep both records and report the
suspected duplicates — a reader can merge later; unmerging a wrong
merge from a published dataset is far harder.

## Across runs

Deduplication keys must be stable across runs, or every resumed or
repeated run re-adds the world. The checkpoint stores records by
key precisely so a later run recognises what it already has.
