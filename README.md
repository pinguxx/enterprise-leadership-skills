# Enterprise AI Engineering & Leadership Skills

Portable, vendor-neutral Agent Skills (`agentskills.io` compatible) for **IT Directors, Engineering Managers, Delivery Managers, and Enterprise Architects** scaling AI-assisted engineering across large organizations.

Works natively with **Claude Code**, **Gemini CLI**, **GitHub Copilot (VS Code)**, **Cursor**, and **Codex**.

## Installation

Install globally via the standard skills CLI:

```bash
npx skills add pinguxx/enterprise-leadership-skills --global
```

Or copy the `skills/` directory into your project's `.agents/skills/` (Gemini CLI, Copilot, Cursor, Codex) or `.claude/skills/` (Claude Code).

## Included Skills

| Skill | Focus Area | Deterministic Audit Script |
| :--- | :--- | :--- |
| `delivery-bottleneck-audit` | Identifies PR review queues, lead time stalls, and batch-size drift | `scripts/audit_pr_flow.py` |
| `ai-governance-gate` | Generates policy-as-code CI gates for AppSec, WCAG, and dependency checks | `scripts/verify_governance_gates.py` |
| `multi-stack-contract` | Audits cross-framework UI/API fragmentation and generates shared contracts | `scripts/scan_stack_drift.py` |
| `protocol-lockin-review` | Evaluates agent/model coupling and enforces open protocol boundaries | `scripts/check_vendor_coupling.py` |
| `ai-roi-scorecard` | Replaces vanity IDE metrics with end-to-end DORA & remediation scorecards | `scripts/compute_delivery_roi.py` |
| `software-factory-topology` | Maps team ownership boundaries, human-in-the-loop gates, and review routing | `scripts/audit_codeowners.py` |

## License

MIT
