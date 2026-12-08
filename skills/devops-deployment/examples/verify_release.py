"""Release-verification script: checks config, health, and version.

Usage: python3 verify_release.py release.json
Exit code 0 when every check passes, 1 otherwise.
Reads no secrets and prints no secret values.
"""

import json
import sys
import urllib.request
import urllib.error

REQUIRED_KEYS = ["version", "health_url", "version_url"]


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    return ok


def main():
    config_path = sys.argv[1]
    results = []
    try:
        with open(config_path) as f:
            config = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[FAIL] config file loads — {exc}")
        return 1
    results.append(check("config file loads", True, config_path))
    missing = [k for k in REQUIRED_KEYS if k not in config]
    results.append(check("config has required keys", not missing, f"missing: {missing}" if missing else "all present"))
    try:
        with urllib.request.urlopen(config["health_url"], timeout=5) as response:
            health = json.loads(response.read())
        ok = response.status == 200 and health.get("status") == "ok"
        results.append(check("health endpoint returns ok", ok, f"HTTP {response.status}, status={health.get('status')}"))
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as exc:
        results.append(check("health endpoint returns ok", False, str(exc)))
    try:
        with urllib.request.urlopen(config["version_url"], timeout=5) as response:
            live = json.loads(response.read())
        ok = live.get("version") == config["version"]
        results.append(check("live version matches release", ok, f"live={live.get('version')}, expected={config['version']}"))
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as exc:
        results.append(check("live version matches release", False, str(exc)))
    passed = sum(results)
    print(f"{passed}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
