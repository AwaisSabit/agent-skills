# Checkpointing and Resume

Long runs fail: networks drop, sites throttle, machines restart.
Checkpointing turns a failure into a pause instead of a restart.

## Checkpoint after every unit

- The unit is a page or a small batch. After each unit, persist two
  things: which units are done, and the records stored so far.
- Write atomically: write the new checkpoint to a temporary file,
  then replace the old one. A crash mid-write then leaves either
  the old checkpoint or the new one, never a torn file. The worked
  example does exactly this with a `.tmp` file and `replace`.
- Keep the checkpoint beside the output, in a format a human can
  inspect — JSON is fine at ordinary scale. A checkpoint nobody can
  read is a checkpoint nobody can debug.

## Resume skips finished work

- On startup, load the checkpoint. Units marked done are skipped,
  not re-fetched. This protects the site from repeat load and the
  dataset from duplicate records.
- Resume must be the default path, not a special mode. Running the
  same command again after a failure continues the run; that is the
  behaviour an operator expects at 2 a.m.
- If the target site or the extraction rules changed between runs,
  say so and start a fresh checkpoint deliberately. Resuming across
  a parser change mixes two datasets under one name.

## What not to do

- **Merge at the end.** Holding all records in memory and writing
  once at the finish loses everything to one failure — and the
  failure usually arrives near the end of a long run, when the loss
  is largest.
- **Checkpoint without records.** Knowing which pages are done is
  useless if the records from them were not stored with the same
  durability.
- **Parallel runs sharing one checkpoint.** Two processes writing
  one checkpoint corrupt it. One run, one checkpoint; scale by
  splitting the target list, not by racing writers.

## Reporting from the checkpoint

The checkpoint doubles as the run's memory: pages done, records
stored, failures recorded. The final report is read from it, not
reconstructed from console output that scrolled away.
