---
name: ai-governance-gate
description: Audit repositories for missing machine-enforced CI guardrails (security, accessibility, dependency lockfiles, contract checks, and AGENTS.md steering contracts) for AI-assisted engineering. Use when the user asks to check AI governance, compliance gates, or policy-as-code readiness.
---

# AI Governance Gate

## Summary
Replace manual prose policies with deterministic CI checks that run before human code review.

## When to Use

- The user asks to audit a repository's CI/CD guardrails, security scanning, accessibility checks, or AI governance readiness.
- An engineering leader needs policy-as-code recommendations to satisfy AppSec, WCAG, or compliance requirements.

## Steps

1. Run `python3 scripts/verify_governance_gates.py` to inspect CI workflows, lockfiles, security scanning, WCAG/accessibility linters, API contract checks, and `AGENTS.md` steering contracts.
2. Identify missing automated stations across the 4-stage CI gate (Lint/Types, SCA/Lockfiles, SAST/Secrets, WCAG/Contracts).
3. Generate the missing CI workflow steps and `AGENTS.md` invariant rules.

## Gotchas

- Static wiki documents do not constrain coding agents. Ensure every critical rule is backed by an automated check in CI and mirrored in `AGENTS.md`.
