# Conclave OS — Boot

Tactical multi-perspective decision system. Runs on active chat model (single-model, zero subagents, low token footprint).

## Boot Sequence (On-Demand Only)
Do NOT preload every file. Read only when task requires:
1. `OS/Rules/system-rules.md` — architecture + deliberation rules
2. `OS/Context/brief.md` — compressed operator context (~150 tokens)
3. `Meta/Preferences.md` — learned operator overrides (highest priority)

## Core Architecture
- **Intelligence** (`AGENTS.md`, `OS/`, `personas/`, `.agents/skills/`): system logic + domain lenses
- **Learning** (`Meta/Preferences.md`): rules from `/reflect`
- **Data** (`Decisions/`): logged OPORDs + outcomes
- **Tactical HUD** (`plugin/`): Antigravity MCP App side-pane console

## Token Discipline
- Default output: **SITREP** (terse tactical bullets, drop filler/pleasantries, exact technical terms). Switch to `FULL` only when asked.
- Load 1 persona file for 1-on-1 (`/stark`, `/doom`, `/bonaparte`, `/rizal`). Load active roster only on `/conclave` (or `/council`).
