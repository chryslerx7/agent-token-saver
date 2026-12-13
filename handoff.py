import subprocess
import sys

# === EDITABLE SETTINGS ===
OUTPUT_FILE = "HANDOFF.md"
RECENT_COMMITS = 5
MAX_DIFF_LINES = 150
IGNORE_FILES = [":!package-lock.json", ":!yarn.lock", ":!pnpm-lock.yaml", ":!dist/*", ":!build/*"]
# =========================

def run_git(args):
    res = subprocess.run(["git"] + args, capture_output=True, text=True)
    return res.stdout.strip() if res.returncode == 0 else f"(Git error: {res.stderr.strip()})"

def generate_handoff(note=""):
    try:
        branch = run_git(["branch", "--show-current"])
        status = run_git(["status", "--short"]) or "Clean working tree (no uncommitted changes)."
        commits = run_git(["log", f"-n {RECENT_COMMITS}", "--oneline"])
        
        # Get compact diff excluding noisy lockfiles
        diff_args = ["diff", "HEAD", "--unified=1", "--"] + IGNORE_FILES
        raw_diff = run_git(diff_args)
        diff_lines = raw_diff.splitlines()
        
        if len(diff_lines) > MAX_DIFF_LINES:
            compact_diff = "\n".join(diff_lines[:MAX_DIFF_LINES]) + f"\n... [Truncated {len(diff_lines) - MAX_DIFF_LINES} more lines]"
        else:
            compact_diff = raw_diff or "No uncommitted code diffs."

        report = [
            "# Multi-Agent Handoff Summary",
            f"**Current Branch:** `{branch}`",
            f"**Optional Note:** {note}" if note else "",
            "\n## 1. Recent Commits",
            f"```text\n{commits}\n```",
            "\n## 2. Modified / Untracked Files",
            f"```text\n{status}\n```",
            "\n## 3. Uncommitted Code Changes (Compact Diff)",
            f"```diff\n{compact_diff}\n```",
            "\n## Next Step Instruction",
            "Review the state above and continue the task without running exploratory git commands."
        ]

        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write("\n".join(line for line in report if line != ""))

        print(f"SUCCESS: Handoff saved to {OUTPUT_FILE} (Branch: {branch}, {len(status.splitlines())} changed items)")
    except Exception as e:
        print(f"ERROR: Failed to generate handoff - {e}")
        sys.exit(1)

if __name__ == "__main__":
    custom_note = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    generate_handoff(custom_note)
