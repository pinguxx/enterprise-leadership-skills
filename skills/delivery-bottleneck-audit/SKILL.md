---
name: delivery-bottleneck-audit
description: Audit repository pull-request flow, diff sizes, review queues, and lead-time bottlenecks caused by high-volume AI code generation.
---

# Delivery Bottleneck Audit

## Purpose
Identify where increased code-generation velocity is flooding downstream review, QA, and release bottlenecks.

## Workflow
1. Run `python3 scripts/audit_pr_flow.py` against the local git history to measure commit batch sizes, churn hotspots, and reviewer concentration.
2. Flag modules where diff volume is growing faster than test or review coverage.
3. Recommend concrete batch-size caps, automated pre-review gates, and CODEOWNERS routing changes.
