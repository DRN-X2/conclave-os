---
name: conclave
description: >-
  Convenes the Conclave OS multi-perspective tactical council (Stark, Von Doom,
  Bonaparte, Rizal, plus any custom personas) in a single low-token model pass.
  Triggers on /conclave, /council, "convene the council", "ask the conclave",
  or when evaluating high-stakes architecture, career, negotiation, or life
  decisions across multiple worldviews.
---

# Conclave Deliberation Protocol (Single-Model, Low-Token)

Run entire deliberation in **1 model pass** using active chat model. **NEVER spawn subagents** unless user explicitly requests external file research.

## Step 1: Minimal Context Load
Read in parallel (skip missing files or any already in context):
1. Workspace `OS/Context/brief.md` and `Meta/Preferences.md` (if present).
2. Workspace `personas/*.md` (excluding `TEMPLATE.md`); if absent, fallback to `../../personas/*.md` adjacent to this `SKILL.md`.

## Step 2: Organic Worldview Rules (Strict)
1. **Independent Reasoning**: Each asset evaluates user scenario in strict first person (`"If I were in your exact position..."`) purely from its own grounded expertise, priorities, and risk tolerance. Do NOT follow scripted rivalries.
2. **Genuine Friction Only**: Trigger rebuttals/clash ONLY where another advisor's concrete move genuinely conflicts with this asset's principles or strategy on this specific scenario.
3. **Natural Convergence Allowed**: When a tactical move is undeniable across multiple lenses, allow alignment and highlight it under `CONVERGENCE` alongside `FRICTION`. Zero filler, zero repeated phrasing.
4. **Mode**: Default **SITREP** (caveman-terse tactical bullets, drop fluff/pleasantries, keep exact technical/strategic terms). Use `FULL` prose only if user specifies `FULL` or `--verbose`.

## Step 3: Output & Palantir HUD Sync
- **If MCP tool `conclave_render` (from `conclave-os` plugin) is available**:
  Call `conclave_render` with the structured payload (`mission`, `mode`, `assets[]`, `convergence`, `friction`, `opord[]`, `premortem`), then reply in chat with a ultra-compact 5-line executive summary so tokens aren't duplicated!
- **If `conclave_render` is NOT available (CLI / other IDE)**:
  Output clean tactical markdown directly:
  - Per Asset (`CALLSIGN [CODENAME]`): 1-line Stance → `DIAGNOSIS` → `EXACT MOVE (01-03)` → `TRAP TO AVOID`
  - `SYNTHESIS`: `CONVERGENCE`, `FRICTION`, `UNIFIED 3-STEP OPORD (24-72H)`, `6-MONTH PRE-MORTEM`

## Step 4: Decision Logging (Optional)
If user passes `--log` or says "log decision", write compact markdown sitrep to `Decisions/YYYY-MM-DD-<slug>.md`.
