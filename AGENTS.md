# Token-Saving Workflow Rules
Always use the local Python utility scripts in this repository instead of running multi-step shell searches or manual browser checks:

1. **Explore Context:** Before searching folders, read project_context.txt (or run python pack.py if it is outdated).
2. **Continue Previous Work:** If HANDOFF.md exists, read it first instead of running git status, git log, or git diff.
3. **Verify Changes:** After editing code, run python verify.py and fix any reported build or console errors until it outputs SUCCESS.
4. **Never run `npm run build`, `npm run dev`, or `tsc` directly.** `verify.py` already runs the build and browser checks internally—running them separately wastes time and tokens.
5. **How to Verify:** When finished editing code, run `python verify.py` once. Fix any reported errors and re-run `python verify.py` until it outputs `SUCCESS`.
