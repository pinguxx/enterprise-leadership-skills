# Enterprise Leadership Skills (`pinguxx/enterprise-leadership-skills`)

Portable, vendor-neutral Agent Skills (`SKILL.md` format) and zero-dependency Python audit scripts for IT Directors, Delivery Managers, and Engineering Leaders scaling AI-assisted engineering across enterprise organizations.

Compatible with **Claude Code**, **Gemini CLI**, **GitHub Copilot**, **Cursor**, and **Codex**.

## Installation

Install the full skill pack globally via `npx`:

```bash
npx skills add pinguxx/enterprise-leadership-skills --global
```

Or copy the `skills/` directory into `.agents/skills/` or `.gemini/skills/` inside any repository.

## Included Skills

| Skill | Purpose | Standalone Script |
| :--- | :--- | :--- |
| `delivery-bottleneck-audit` | Audit PR batch sizes, 30-day rework/fix ratios, test-to-code churn, and reviewer concentration | `python3 skills/delivery-bottleneck-audit/scripts/audit_pr_flow.py` |
| `ai-governance-gate` | Audit repos for `AGENTS.md`, CI workflows, lockfiles, security scanning, and WCAG/contract gates | `python3 skills/ai-governance-gate/scripts/verify_governance_gates.py` |
| `multi-stack-contract` | Detect multi-framework UI sprawl and enforce shared W3C design tokens & open contracts | `python3 skills/multi-stack-contract/scripts/scan_stack_drift.py` |
| `protocol-lockin-review` | Locate direct imports of proprietary LLM SDKs and enforce open protocol adapters (MCP/OpenAPI) | `python3 skills/protocol-lockin-review/scripts/check_vendor_coupling.py` |
| `ai-roi-scorecard` | Compute delivery stability, 30-day rework, and test-touch metrics instead of vanity LOC counts | `python3 skills/ai-roi-scorecard/scripts/compute_delivery_roi.py` |
| `software-factory-topology` | Audit `CODEOWNERS` coverage and partition paths into fast-track vs. gated architecture lanes | `python3 skills/software-factory-topology/scripts/audit_codeowners.py` |
