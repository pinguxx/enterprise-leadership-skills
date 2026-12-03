#!/usr/bin/env python3
import os
import re

VENDOR_PATTERNS = re.compile(r"(openai|@anthropic-ai|@google/generative-ai|langchain|llamaindex)")


def main():
    hits = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", ".venv"}]
        for fn in files:
            if fn.endswith((".ts", ".tsx", ".js", ".jsx", ".py")):
                path = os.path.join(root, fn)
                try:
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        for idx, line in enumerate(f, 1):
                            if VENDOR_PATTERNS.search(line):
                                hits.append((path, idx, line.strip()))
                except Exception:
                    pass
    print(f"Proprietary AI SDK references found: {len(hits)}")
    for path, idx, line in hits[:25]:
        print(f"  {path}:{idx} -> {line[:100]}")


if __name__ == "__main__":
    main()
