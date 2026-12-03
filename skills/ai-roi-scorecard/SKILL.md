---
name: ai-roi-scorecard
description: Generate a delivery-focused engineering scorecard from git history (commit cadence, revert rate, test-to-code ratio) instead of vanity IDE acceptance metrics. Use when the user asks to measure AI engineering ROI, DORA stability, or executive delivery scorecards.
---

# AI ROI Scorecard

## Summary
Equip IT Directors and Delivery Managers with objective delivery health indicators rather than lines-of-code vanity metrics.

## When to Use

- The user asks how to measure AI engineering ROI, delivery stability, or executive scorecards.
- Leadership needs to evaluate whether AI tooling is improving production outcomes or increasing revert/hotfix rates.

## Steps

1. Run `python3 scripts/compute_delivery_roi.py` to calculate recent commit throughput, revert/hotfix ratio, and test file change ratio.
2. Present findings in an executive scorecard highlighting delivery stability alongside speed.

## Gotchas

- IDE code acceptance rate and lines of code generated are vanity metrics that do not correlate with customer value or lower change failure rates.
