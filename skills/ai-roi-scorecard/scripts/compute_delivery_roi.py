#!/usr/bin/env python3
import subprocess
import sys


def main():
    try:
        log = subprocess.check_output(
            ["git", "log", "-n", "100", "--name-only", "--pretty=format:COMMIT:%s"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except Exception as e:
        print(f"Git history unavailable: {e}")
        sys.exit(0)

    total_commits = 0
    reverts_or_hotfixes = 0
    test_touches = 0
    in_test_commit = False

    for line in log.splitlines():
        if line.startswith("COMMIT:"):
            if in_test_commit:
                test_touches += 1
            in_test_commit = False
            total_commits += 1
            msg = line[7:].lower()
            if any(k in msg for k in ["revert", "hotfix", "rollback", "fixup"]):
                reverts_or_hotfixes += 1
        elif line.strip():
            lower = line.lower()
            if "test" in lower or "spec" in lower:
                in_test_commit = True
    if in_test_commit:
        test_touches += 1

    print(f"Window: Last {total_commits} commits")
    print(f"Revert / Hotfix Commits: {reverts_or_hotfixes} ({(reverts_or_hotfixes/max(total_commits,1))*100:.1f}%)")
    print(f"Commits Touching Tests:  {test_touches} ({(test_touches/max(total_commits,1))*100:.1f}%)")


if __name__ == "__main__":
    main()
