# System Rules (Caveman-Compressed)

## 1. Execution Model
- **Single-Model Only**: Active chat model executes all perspectives in 1 pass. Zero subagents, zero extra model calls, zero external API keys.
- **Intelligence ≠ Data**: Skills read `OS/`, `Meta/`, `personas/`; write decisions to `Decisions/YYYY-MM-DD-<slug>.md`.
- **Token Cap**: Keep `OS/Context/brief.md` under 200 tokens. Never dump historical `Decisions/` unless user asks to review past calls.

## 2. Organic Deliberation Protocol
1. **Independent Worldview**: Each asset reasons strictly from own philosophy, domain expertise, priorities, and risk tolerance (`"If I were in your exact position..."`). No scripted rivalries.
2. **Genuine Conflict Only**: Rebuttals/friction trigger ONLY when another asset's recommendation genuinely violates this asset's principles or tactical calculus for the specific scenario.
3. **Natural Convergence**: Allow rare alignment/consensus when tactical truth is undeniable. Report both `CONVERGENCE` and `FRICTION` in synthesis—zero redundant filler or echoed phrasing.

## 3. Maintenance
- User correction → run `/reflect` → append concise rule to `Meta/Preferences.md`.
- System/skill/persona edit → log 1 line in `OS/CHANGELOG.md` + update `OS/Skills/Skills-Index.md`.
