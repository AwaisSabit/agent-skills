"""Small static check for the sign-up form.

Reports: inputs without a linked label, and a missing aria-live
region for errors. Run with: python check.py
"""

from html.parser import HTMLParser


class FormChecker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.labels = set()
        self.inputs = []
        self.live_regions = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "label" and "for" in attrs:
            self.labels.add(attrs["for"])
        if tag == "input":
            self.inputs.append(attrs.get("id", "(no id)"))
        if attrs.get("aria-live"):
            self.live_regions += 1


with open("signup.html", encoding="utf-8") as f:
    checker = FormChecker()
    checker.feed(f.read())

problems = []
for input_id in checker.inputs:
    if input_id not in checker.labels:
        problems.append(f"input #{input_id} has no linked <label>")
if checker.live_regions == 0:
    problems.append("no region with aria-live for errors or status messages")

if problems:
    print("Problems found:")
    for problem in problems:
        print(f"  - {problem}")
else:
    print("No problems found.")
