#!/usr/bin/env python3
import os

CHECKS = [
    ("Repository Agent Contract", ["AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md"]),
    ("CI Pipeline Configuration", [".github/workflows", ".gitlab-ci.yml", "Jenkinsfile"]),
    ("Dependency Lockfile", ["package-lock.json", "pnpm-lock.yaml", "yarn.lock", "Cargo.lock", "poetry.lock"]),
    ("Security / Code Scanning", [".github/workflows/codeql.yml", ".semgrep.yml", "SECURITY.md"]),
]

def main():
    print("Enterprise AI Governance Gate Audit")
    print("=" * 40)
    for label, paths in CHECKS:
        found = [p for p in paths if os.path.exists(p)]
        status = f"PASS ({', '.join(found)})" if found else "MISSING"
        print(f"[{status}] {label}")

if __name__ == "__main__":
    main()
