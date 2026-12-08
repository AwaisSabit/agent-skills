"""Check a Markdown doc: every Python code sample must parse,
and every relative link must point at a file that exists."""
import ast
import re
import sys
from pathlib import Path

doc = Path(sys.argv[1])
text = doc.read_text(encoding="utf-8")
problems = []

fence = re.compile(r"^```(\w*)\s*$")
in_block = False
language = ""
block_lines = []
start_line = 0
for number, line in enumerate(text.splitlines(), start=1):
    match = fence.match(line)
    if match and not in_block:
        in_block, language, block_lines, start_line = True, match.group(1), [], number
    elif match and in_block:
        in_block = False
        if language == "python":
            try:
                ast.parse("\n".join(block_lines))
            except SyntaxError as error:
                problems.append(f"line {start_line}: code sample does not parse: {error}")
    elif in_block:
        block_lines.append(line)

for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
    if target.startswith(("http://", "https://", "mailto:", "#")):
        continue
    path = target.split("#", 1)[0]
    if path and not (doc.parent / path).is_file():
        problems.append(f"broken link: {target}")

if problems:
    print(f"{doc}: FAIL")
    for problem in problems:
        print(f"  - {problem}")
    sys.exit(1)
print(f"{doc}: OK — all Python samples parse, all relative links resolve.")
