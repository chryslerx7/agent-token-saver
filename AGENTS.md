# Token-Saving Workflow Rules
Always use the local Python utility scripts in this repository instead of running multi-step shell searches or manual browser checks:

1. **Explore Context:** Before searching folders, read project_context.txt (or run python pack.py if it is outdated).
2. **Continue Previous Work:** If HANDOFF.md exists, read it first instead of running git status, git log, or git diff.
3. **Verify Changes:** After editing code, run python verify.py and fix any reported build or console errors until it outputs SUCCESS.
