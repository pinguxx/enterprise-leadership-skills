---
name: protocol-lockin-review
description: Audit codebases for tight coupling to proprietary LLM SDKs or single-vendor agent harnesses and enforce open protocol boundaries. Use when the user asks to evaluate vendor lock-in, AI SDK coupling, or open protocol architecture.
---

# Protocol Lock-In Review

## Summary
Protect multi-year enterprise platform investments by isolating model and agent vendor SDKs behind open interfaces and schemas.

## When to Use

- The user asks to evaluate build-vs-buy trade-offs, AI vendor lock-in, or SDK coupling in a codebase.
- An architect wants to decouple frontend or core business logic from specific LLM providers.

## Steps

1. Run `python3 scripts/check_vendor_coupling.py` to locate direct imports of proprietary AI SDKs across business logic and UI layers.
2. Refactor direct vendor calls behind an internal adapter interface or open protocol (MCP, OpenAPI, JSON Schema).

## Gotchas

- Direct SDK imports inside UI components or core domain handlers make model swaps expensive and error-prone.
