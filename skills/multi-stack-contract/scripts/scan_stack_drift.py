#!/usr/bin/env python3
import json
import os
import re

def main():
    frameworks = set()
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build"}]
        if "package.json" in files:
            try:
                with open(os.path.join(root, "package.json"), "r", encoding="utf-8") as f:
                    data = json.load(f)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                for fw in ["react", "vue", "@angular/core", "svelte", "lit"]:
                    if fw in deps:
                        frameworks.add(fw)
            except Exception:
                pass
    print(f"Detected UI frameworks across workspace: {sorted(frameworks) if frameworks else 'None'}")
    if len(frameworks) > 1:
        print("WARNING: Multi-framework stack detected. Enforce shared design tokens and framework-agnostic contracts.")

if __name__ == "__main__":
    main()
