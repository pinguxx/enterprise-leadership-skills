---
name: delivery-bottleneck-audit
description: Audit repository pull-request flow, commit batch sizes, 30-day rework ratios, review queues, and lead-time bottlenecks caused by high-volume AI code generation. Use when the user asks to audit delivery throughput, PR bottlenecks, code churn, rework rates, or review queues.
---

# Delivery Bottleneck Audit

## Summary
Identify where increased code-generation velocity is flooding downstream review, QA, and release bottlenecks across enterprise repositories.

## When to Use

- The user asks to audit PR flow, commit batch sizes, rework rates, or delivery lead times.
- Engineering teams report stalled pull requests or senior reviewer burnout after adopting AI coding tools.
- The user provides git logs, repository archives, or delivery metrics for bottleneck analysis.

## Steps

1. Run `python3 scripts/audit_pr_flow.py` against the target repository (or analyze pasted git history) to measure commit batch sizes (>400 and >500 LOC), churn hotspots, test-touch ratios, fix/revert rework rates, and reviewer concentration.
2. Check whether `AGENTS.md` is present to guide generation and automated PR review.
3. Flag modules where diff volume is growing faster than test or review coverage.
4. Recommend concrete diff-size caps (<400 functional lines), pre-code specs, deterministic CI gates, and `CODEOWNERS` routing changes.

## Gotchas

- High commit volume without corresponding test changes or rising fix/revert commits indicates unverified code inventory rather than true delivery throughput.
