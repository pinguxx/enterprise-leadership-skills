---
name: ai-governance-gate
description: Audit repositories for missing machine-enforced CI guardrails (security, accessibility, dependency allowlists, and repo contracts) for AI-assisted engineering.
---

# AI Governance Gate

## Purpose
Replace manual prose policies with deterministic CI checks that run before human code review.

## Workflow
1. Run `python3 scripts/verify_governance_gates.py` to inspect CI workflows, lockfiles, and repository steering contracts.
2. Identify missing automated gates (linting, typechecking, security scanning, accessibility checks, and `AGENTS.md`).
3. Generate the missing CI workflow steps and repository invariant rules.
