---
name: software-factory-topology
description: Audit CODEOWNERS, approval boundaries, and human-in-the-loop review routing for AI-assisted engineering teams.
---

# Software Factory Topology

## Purpose
Prevent senior architect burnout by aligning ownership boundaries and automated gates with risk tiers.

## Workflow
1. Run `python3 scripts/audit_codeowners.py` to check for CODEOWNERS coverage and single-reviewer bottlenecks.
2. Partition paths into low-risk (auto-verified by CI) and high-risk (mandatory senior architect sign-off).
