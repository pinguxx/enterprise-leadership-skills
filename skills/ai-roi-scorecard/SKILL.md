---
name: ai-roi-scorecard
description: Generate a delivery-focused engineering scorecard from git history (commit cadence, revert rate, test-to-code ratio) instead of vanity IDE acceptance metrics.
---

# AI ROI Scorecard

## Purpose
Equip IT Directors and Delivery Managers with objective delivery health indicators rather than lines-of-code vanity metrics.

## Workflow
1. Run `python3 scripts/compute_delivery_roi.py` to calculate recent commit throughput, revert/hotfix ratio, and test file change ratio.
2. Present findings in an executive scorecard highlighting delivery stability alongside speed.
