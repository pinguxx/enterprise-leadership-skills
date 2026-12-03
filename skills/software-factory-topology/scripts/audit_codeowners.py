#!/usr/bin/env python3
import os

CANDIDATES = ["CODEOWNERS", ".github/CODEOWNERS", "docs/CODEOWNERS"]


def main():
    found = next((p for p in CANDIDATES if os.path.exists(p)), None)
    if not found:
        print("MISSING: No CODEOWNERS file found. High-risk modules lack explicit approval routing.")
        return
    with open(found, "r", encoding="utf-8") as f:
        rules = [l.strip() for l in f if l.strip() and not l.strip().startswith("#")]
    print(f"Found {found} with {len(rules)} ownership rules.")
    for r in rules[:20]:
        print(f"  {r}")


if __name__ == "__main__":
    main()
