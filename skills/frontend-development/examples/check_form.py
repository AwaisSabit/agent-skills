"""Check the sign-in form for the accessibility and structure
properties the frontend skill's worked example claims."""

import sys
from pathlib import Path
from html.parser import HTMLParser

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


class FormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.labels = {}       # for -> label text
        self.inputs = []       # dicts of input attrs
        self.errors = []       # error elements
        self.status = None
        self.buttons = []
        self.in_main = False
        self.saw_main = False
        self.in_h1 = False
        self.h1_text = ""
        self.form_attrs = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_main = True
            self.saw_main = True
        if tag == "h1":
            self.in_h1 = True
        if tag == "form":
            self.form_attrs = a
        if tag == "label" and "for" in a:
            self.labels[a["for"]] = True
        if tag == "input":
            self.inputs.append(a)
        if tag in ("p", "div") and a.get("role") == "alert":
            self.errors.append(a)
        if tag == "p" and a.get("aria-live") == "polite":
            self.status = a
        if tag == "button":
            self.buttons.append(a)

    def handle_data(self, data):
        if self.in_h1:
            self.h1_text += data.strip()

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag == "h1":
            self.in_h1 = False


with open(Path(__file__).resolve().parent / "signin.html", encoding="utf-8") as f:
    parser = FormParser()
    parser.feed(f.read())

check("page has a main landmark", parser.saw_main)
check("page has exactly one h1", parser.h1_text == "Sign in")
check("form uses method post", parser.form_attrs.get("method") == "post")
check("every input has a matching label",
      all(i.get("id") in parser.labels for i in parser.inputs))
check("every input has an autocomplete value",
      all("autocomplete" in i for i in parser.inputs))
check("every input points at an error element",
      all(i.get("aria-describedby") in
          {e.get("id") for e in parser.errors} for i in parser.inputs))
check("error elements use role=alert",
      len(parser.errors) == 2 and
      all(e.get("role") == "alert" for e in parser.errors))
check("a polite live region reports form status", parser.status is not None)
check("submit button has type=submit",
      any(b.get("type") == "submit" for b in parser.buttons))

passed = sum(1 for _, ok in CHECKS if ok)
print(f"checks passed: {passed}/{len(CHECKS)}")
sys.exit(0 if passed == len(CHECKS) else 1)
