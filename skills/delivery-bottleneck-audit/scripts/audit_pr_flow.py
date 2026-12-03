#!/usr/bin/env python3
import os
import subprocess
import sys
from collections import Counter


def main():
    has_agents_md = os.path.exists("AGENTS.md")
    print(f"AGENTS.md steering contract: {'PRESENT' if has_agents_md else 'MISSING'}")

    try:
        out = subprocess.check_output(
            ["git", "log", "-n", "100", "--shortstat", "--pretty=format:COMMIT|%h|%an|%s"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except Exception as e:
        print(f"Git history unavailable: {e}")
        sys.exit(0)

    commits = []
    current = None
    for line in out.splitlines():
        if line.startswith("COMMIT|"):
            if current:
                commits.append(current)
            _, h, author, subject = line.split("|", 3)
            current = {
                "hash": h,
                "author": author,
                "subject": subject,
                "insertions": 0,
                "deletions": 0,
            }
        elif "changed" in line and current:
            for p in line.strip().split(","):
                p = p.strip()
                if "insertion" in p:
                    current["insertions"] = int(p.split()[0])
                elif "deletion" in p:
                    current["deletions"] = int(p.split()[0])
    if current:
        commits.append(current)

    over_400 = [c for c in commits if (c["insertions"] + c["deletions"]) > 400]
    over_500 = [c for c in commits if (c["insertions"] + c["deletions"]) > 500]
    rework = [
        c
        for c in commits
        if any(k in c["subject"].lower() for k in ["fix", "hotfix", "revert", "rollback", "bug"])
    ]
    authors = Counter(c["author"] for c in commits)

    print(f"Analyzed {len(commits)} recent commits.")
    print(f"Commits exceeding 400 LOC cap: {len(over_400)} ({(len(over_400)/max(len(commits),1))*100:.1f}%)")
    print(f"High-diff commits (>500 LOC):  {len(over_500)} ({(len(over_500)/max(len(commits),1))*100:.1f}%)")
    print(f"Fix / Hotfix / Revert commits: {len(rework)} ({(len(rework)/max(len(commits),1))*100:.1f}%)")
    if authors:
        top_author, top_count = authors.most_common(1)[0]
        print(f"Top committer concentration:   {top_author} ({top_count}/{len(commits)} commits)")
    for c in over_400[:10]:
        print(f"  - {c['hash']} ({c['author']}): +{c['insertions']}/-{c['deletions']} | {c['subject']}")


if __name__ == "__main__":
    main()
