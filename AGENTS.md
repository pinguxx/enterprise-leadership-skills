# AGENTS.md — Repository Standards & Invariants

## Purpose
This repository provides portable Agent Skills (`SKILL.md`) and zero-dependency Python audit scripts for enterprise engineering leaders.

## Standards & Constraints
- **Zero third-party Python dependencies:** All scripts under `skills/*/scripts/` must use only the Python 3 standard library (`os`, `sys`, `re`, `json`, `subprocess`, `pathlib`) so they run in any locked-down enterprise CI or developer environment without `pip install`.
- **Vendor neutrality:** Never hardcode vendor-specific paths or lock instructions to a single AI harness. Use `AGENTS.md` and standard `SKILL.md` frontmatter (`name`, `description`).
- **Safe read-only audits:** Audit scripts must inspect repository state without mutating working trees or network resources.

## Verification
Run all audit scripts against the repository root before opening a pull request:
```bash
python3 skills/delivery-bottleneck-audit/scripts/audit_pr_flow.py
python3 skills/ai-governance-gate/scripts/verify_governance_gates.py
python3 skills/multi-stack-contract/scripts/scan_stack_drift.py
python3 skills/protocol-lockin-review/scripts/check_vendor_coupling.py
python3 skills/ai-roi-scorecard/scripts/compute_delivery_roi.py
python3 skills/software-factory-topology/scripts/audit_codeowners.py
```
