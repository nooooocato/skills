"""Audits Conductor workspace state, supporting fresh setup, resumption, and v1->v2 upgrades."""

import json
import os
import sys


def determine_resumption():
    """Inspects project root and conductor/ artifacts to classify setup/upgrade status."""
    conductor_dir = "conductor"

    v1_core = [
        ("product.md", "Product Definition"),
        ("tech-stack.md", "Technology Stack"),
        ("workflow.md", "Workflow Configuration"),
    ]
    v2_extensions = [
        ("architecture-paradigms.md", "Architecture Paradigms (Tier-1 Constitution)"),
        ("decisions/ACTIVE.md", "Active Decisions Ledger (Tier-2 Metabolism)"),
        ("release-checklist.md", "Hotfix & Release Checklist (Lazy-Loaded)"),
    ]
    optional_items = [
        ("product-guidelines.md", "Product / API Guidelines"),
        ("code_styleguides", "Code Style Guides"),
        ("tracks.md", "Tracks Registry"),
    ]

    checklist = {}
    for rel_path, _ in v1_core + v2_extensions + optional_items:
        checklist[rel_path] = os.path.exists(os.path.join(conductor_dir, rel_path))

    has_index = os.path.exists(os.path.join(conductor_dir, "index.md"))
    has_agents_md = os.path.exists("AGENTS.md")
    checklist["index.md"] = has_index
    checklist["../AGENTS.md"] = has_agents_md

    has_all_v1 = all(checklist[p] for p, _ in v1_core) and has_index
    has_all_v2 = (
        has_all_v1
        and all(checklist[p] for p, _ in v2_extensions)
        and has_agents_md
    )

    mode = "fresh_or_resume"
    if has_all_v2:
        mode = "complete_v2"
    elif has_all_v1 and not has_all_v2:
        mode = "upgrade_v1_to_v2"

    next_step = None
    for rel_path, step_name in v1_core + v2_extensions:
        if not checklist[rel_path]:
            next_step = {"step": step_name, "file": f"conductor/{rel_path}"}
            break
    if next_step is None and not has_index:
        next_step = {"step": "Context Index (Handshake)", "file": "conductor/index.md"}
    if next_step is None and not has_agents_md:
        next_step = {"step": "Root Agent Routing Map", "file": "AGENTS.md"}

    return {
        "setup_complete": has_all_v2,
        "legacy_v1_complete": has_all_v1 and not has_all_v2,
        "mode": mode,
        "checklist": checklist,
        "next_step": next_step,
    }


if __name__ == "__main__":
    print(json.dumps(determine_resumption(), indent=2))
    sys.exit(0)
