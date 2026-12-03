---
name: multi-stack-contract
description: Detect multi-framework UI/API duplication across enterprise repositories and standardize shared schemas, design tokens, and web-standard contracts. Use when the user asks about multi-stack sprawl, cross-framework standardization, or shared design tokens.
---

# Multi-Stack Contract

## Summary
Prevent AI coding agents from multiplying maintenance TCO across React, Vue, Angular, and legacy codebases.

## When to Use

- The user asks to audit workspace repositories for framework sprawl or duplicate UI stacks.
- An IT Director or Enterprise Architect wants to standardize design tokens or cross-framework contracts.

## Steps

1. Run `python3 scripts/scan_stack_drift.py` to detect multiple frontend frameworks and duplicate UI dependencies across workspaces.
2. Consolidate shared design tokens into W3C JSON tokens and standardize cross-stack interfaces on framework-agnostic contracts.

## Gotchas

- Rebuilding identical agentic UI components per framework multiplies maintenance, security, and accessibility audit costs.
