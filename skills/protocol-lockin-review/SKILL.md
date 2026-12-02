---
name: protocol-lockin-review
description: Audit codebases for tight coupling to proprietary LLM SDKs or single-vendor agent harnesses and enforce open protocol boundaries.
---

# Protocol Lock-In Review

## Purpose
Protect multi-year enterprise platform investments by isolating model/agent vendor SDKs behind open interfaces and schemas.

## Workflow
1. Run `python3 scripts/check_vendor_coupling.py` to locate direct imports of proprietary AI SDKs across business logic and UI layers.
2. Refactor direct vendor calls behind an internal adapter interface or open protocol (MCP, OpenAPI, JSON Schema).
