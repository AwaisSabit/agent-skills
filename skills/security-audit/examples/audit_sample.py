"""A small audit script: find hardcoded secrets and unparameterised
queries in a Python file, using the syntax tree. Run it on a file
with:  python3 audit_sample.py <path>
"""

import ast
import sys

SECRET_WORDS = ("password", "secret", "api_key", "token", "passwd")


def find_hardcoded_secrets(tree):
    findings = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(
                node.value, ast.Constant) and isinstance(node.value.value, str):
            for target in node.targets:
                if isinstance(target, ast.Name) and any(
                        word in target.id.lower() for word in SECRET_WORDS):
                    findings.append(
                        (node.lineno,
                         f"hardcoded secret assigned to {target.id} "
                         f"(value not shown)"))
    return findings


def find_unparameterised_queries(tree):
    # Step 1: names assigned a string built by joining, formatting, or
    # an f-string. Those names carry user input into a query.
    tainted = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            value = node.value
            built = isinstance(value, (ast.BinOp, ast.JoinedStr)) or (
                isinstance(value, ast.Call)
                and getattr(value.func, "attr", "") == "format")
            if built:
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        tainted.add(target.id)
    # Step 2: execute() calls whose query is built inline, or comes
    # from a tainted name.
    findings = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        name = getattr(func, "attr", "") or getattr(func, "id", "")
        if name not in ("execute", "executemany"):
            continue
        if not node.args:
            continue
        first = node.args[0]
        built_from_input = isinstance(
            first, (ast.BinOp, ast.JoinedStr)) or (
                isinstance(first, ast.Call)
                and getattr(first.func, "attr", "") == "format") or (
                isinstance(first, ast.Name) and first.id in tainted)
        if built_from_input:
            findings.append(
                (node.lineno,
                 "query built by joining strings instead of parameters"))
    return findings


def main(path):
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    findings = find_hardcoded_secrets(tree) + find_unparameterised_queries(tree)
    for lineno, message in sorted(findings):
        print(f"{path}:{lineno}: {message}")
    print(f"findings: {len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
