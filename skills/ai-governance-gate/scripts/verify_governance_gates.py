#!/usr/bin/env python3
import json
import os

CHECKS = [
    ("Repository Agent Contract", ["AGENTS.md"]),
    ("CI Pipeline Configuration", [".github/workflows", ".gitlab-ci.yml", "Jenkinsfile", "azure-pipelines.yml"]),
    ("Dependency Lockfile (SCA)", ["package-lock.json", "pnpm-lock.yaml", "yarn.lock", "Cargo.lock", "poetry.lock", "uv.lock"]),
    ("Security / Code Scanning (SAST)", [".github/workflows/codeql.yml", ".semgrep.yml", ".snyk", "SECURITY.md"]),
    ("Ownership Routing (CODEOWNERS)", ["CODEOWNERS", ".github/CODEOWNERS", "docs/CODEOWNERS"]),
]


def check_a11y_and_contracts():
    a11y_found = False
    contract_found = any(
        os.path.exists(p) for p in ["openapi.yaml", "openapi.json", "swagger.json", "buf.yaml", "schema.graphql"]
    )
    if os.path.exists("package.json"):
        try:
            with open("package.json", "r", encoding="utf-8") as f:
                pkg = json.load(f)
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            a11y_pkgs = {"axe-core", "@axe-core/cli", "@axe-core/playwright", "pa11y", "eslint-plugin-jsx-a11y"}
            if a11y_pkgs.intersection(deps.keys()):
                a11y_found = True
        except Exception:
            pass
    return a11y_found, contract_found


def main():
    print("Enterprise AI Governance Gate Audit")
    print("=" * 42)
    for label, paths in CHECKS:
        found = [p for p in paths if os.path.exists(p)]
        status = f"PASS ({', '.join(found)})" if found else "MISSING"
        print(f"[{status}] {label}")

    a11y_found, contract_found = check_a11y_and_contracts()
    print(f"[{'PASS' if a11y_found else 'MISSING'}] Automated Accessibility Gate (WCAG / axe / pa11y)")
    print(f"[{'PASS' if contract_found else 'MISSING'}] API / Schema Contract Definition (OpenAPI / Protobuf / GraphQL)")


if __name__ == "__main__":
    main()
