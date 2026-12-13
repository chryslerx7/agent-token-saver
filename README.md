# Agent Token Saver Toolkit

Lightweight, zero-token Python scripts to cut AI coding agent token usage in OpenCode, Gemini CLI, and Antigravity.

## Tools Included
- **pack.py** — Bundles clean source code into project_context.txt (ignoring 
ode_modules and lockfiles).
- **erify.py** — Runs 
pm run build and checks localhost:5173 in headless Chromium for runtime/console errors.
- **handoff.py** — Exports current Git branch, recent commits, and a compact diff into HANDOFF.md for seamless multi-agent switching.

## Quick Setup
`ash
pip install -r requirements.txt
playwright install chromium
`

## Usage
`ash
python pack.py
python verify.py
python handoff.py 'Optional status note for the next agent'
`" 

