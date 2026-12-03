---
name: software-factory-topology
description: Audit CODEOWNERS, approval boundaries, and human-in-the-loop review routing for AI-assisted engineering teams. Use when the user asks about team topology, CODEOWNERS routing, or human-in-the-loop review boundaries.
---

# Software Factory Topology

## Summary
Prevent senior architect burnout by aligning ownership boundaries and automated gates with risk tiers.

## When to Use

- The user asks to audit CODEOWNERS, approval routing, or team boundaries for AI-assisted development.
- An IT Director or Engineering Manager wants to separate low-risk automated merges from high-risk architectural reviews.

## Steps

1. Run `python3 scripts/audit_codeowners.py` to check for CODEOWNERS coverage and single-reviewer bottlenecks.
2. Partition repository paths into low-risk (auto-verified by CI) and high-risk (mandatory senior architect sign-off).

## Gotchas

- Routing every AI-generated diff through the same small group of senior architects creates an immediate organizational bottleneck.
