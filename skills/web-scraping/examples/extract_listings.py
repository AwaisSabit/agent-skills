"""Extract listings from saved pages: checkpoint, dedupe, stay honest.

Three habits this example demonstrates:

1. Parse saved HTML with the standard library. The fetching step is
   separate, so extraction can be tested without the network.
2. Checkpoint after every page. A run that stops halfway resumes
   from the checkpoint instead of starting over or losing work.
3. Report only what the page actually says. A missing phone number
   is "Unknown", never a guess. A listing seen twice is stored once.

In a real run the pages come from polite, rate-limited fetching
(see the skill). Here they are local fixture files, so the example
runs anywhere and touches no website.

Run it:

    python3 extract_listings.py
"""

import json
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).parent
CHECKPOINT = HERE / "checkpoint.json"
UNKNOWN = "Unknown"
FIELDS = ("name", "area", "phone", "rating")


class ListingParser(HTMLParser):
    """Collect one dict per <div class="listing"> on the page."""

    def __init__(self) -> None:
        super().__init__()
        self.listings: list[dict] = []
        self._current: dict | None = None
        self._field: str | None = None

    def handle_starttag(self, tag: str, attrs: list) -> None:
        attributes = dict(attrs)
        classes = attributes.get("class", "").split()
        if tag == "div" and "listing" in classes:
            self._current = {"id": attributes.get("data-id", UNKNOWN)}
        elif self._current is not None and classes and classes[0] in FIELDS:
            self._field = classes[0]

    def handle_data(self, data: str) -> None:
        if self._current is not None and self._field is not None:
            text = data.strip()
            if text:
                self._current[self._field] = text

    def handle_endtag(self, tag: str) -> None:
        if tag == "div" and self._current is not None:
            for field_name in FIELDS:
                self._current.setdefault(field_name, UNKNOWN)
            self.listings.append(self._current)
            self._current = None
        self._field = None


def extract(html: str) -> list[dict]:
    parser = ListingParser()
    parser.feed(html)
    return parser.listings


def load_checkpoint() -> dict:
    if CHECKPOINT.exists():
        return json.loads(CHECKPOINT.read_text(encoding="utf-8"))
    return {"done_pages": [], "listings": {}}


def save_checkpoint(state: dict) -> None:
    # Write to a temp file, then replace: a crash mid-write must not
    # corrupt the only copy of the progress so far.
    temp = CHECKPOINT.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    temp.replace(CHECKPOINT)


def run(pages: list[str]) -> dict:
    state = load_checkpoint()
    for page in pages:
        if page in state["done_pages"]:
            print(f"{page}: already done, skipped")
            continue
        found = extract((HERE / page).read_text(encoding="utf-8"))
        new = 0
        for listing in found:
            if listing["id"] not in state["listings"]:
                state["listings"][listing["id"]] = listing
                new += 1
        state["done_pages"].append(page)
        save_checkpoint(state)
        print(f"{page}: {len(found)} listings on page, {new} new")
    return state


def backoff_delays(attempts: int, base: float = 1.0, cap: float = 60.0) -> list[float]:
    """Exponential backoff schedule for retrying a failed fetch.

    Returned as data so the schedule itself can be tested without
    sleeping. A real fetcher sleeps each delay, adds jitter, and
    stops at the attempt limit instead of retrying forever.
    """
    return [min(base * 2**i, cap) for i in range(attempts)]


def main() -> None:
    # Start clean so the demo output is the same every run.
    CHECKPOINT.unlink(missing_ok=True)

    state = run(["page1.html", "page2.html"])
    print(f"unique listings stored: {len(state['listings'])}")
    for listing in state["listings"].values():
        print(
            f"  {listing['id']} {listing['name']} | {listing['area']} | "
            f"phone {listing['phone']} | rating {listing['rating']}"
        )

    # A second run resumes from the checkpoint and does no work twice.
    print("second run (resume):")
    run(["page1.html", "page2.html"])

    print(f"retry backoff schedule: {backoff_delays(5)}")


if __name__ == "__main__":
    main()
