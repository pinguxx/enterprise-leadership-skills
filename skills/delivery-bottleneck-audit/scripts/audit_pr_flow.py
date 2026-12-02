#!/usr/bin/env python3
import subprocess
import sys

def main():
    try:
        out = subprocess.check_output(
            ["git", "log", "-n", "50", "--shortstat", "--pretty=format:%h|%an|%s"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except Exception as e:
        print(f"Git history unavailable: {e}")
        sys.exit(0)

    commits = []
    current = None
    for line in out.splitlines():
        if "|" in line:
            if current:
                commits.append(current)
            h, author, subject = line.split("|", 2)
            current = {"hash": h, "author": author, "subject": subject, "insertions": 0, "deletions": 0}
        elif "changed" in line and current:
            parts = line.strip().split(",")
            for p in parts:
                p = p.strip()
                if "insertion" in p:
                    current["insertions"] = int(p.split()[0])
                elif "deletion" in p:
                    current["deletions"] = int(p.split()[0])
    if current:
        commits.append(current)

    large_batches = [c for c in commits if (c["insertions"] + c["deletions"]) > 500]
    print(f"Analyzed {len(commits)} recent commits.")
    print(f"High-diff commits (>500 LOC changed): {len(large_batches)}")
    for c in large_batches[:10]:
        print(f"  - {c['hash']} ({c['author']}): +{c['insertions']}/-{c['deletions']} | {c['subject']}")

if __name__ == "__main__":
    main()
