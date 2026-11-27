# Conclave OS

**Tactical Multi-Perspective Second Brain & Palantir-Style HUD for Agentic IDEs.**

Conclave OS turns your active chat model into a structured adversarial decision chamber—combining a markdown-first personal OS (inspired by [`personal-os-starter`](https://github.com/DRN-X2/personal-os-starter)) with an interactive **Palantir Gotham-inspired Tactical HUD** built on the [MCP Apps standard](https://github.com/modelcontextprotocol/ext-apps) for **Google Antigravity**.

- **Zero External API Keys**: Uses whichever model you already selected in chat (Gemini, Claude, GPT, etc.).
- **Zero Subagent Bloat (`1x` Single-Pass)**: All perspectives run in one structured pass—no 4x token multiplier.
- **Caveman-Compressed (`SITREP` Mode)**: Pre-compressed persona specs (`~140 tokens` each) + terse military `SITREP` output slash token burn by ~65%.
- **Portable**: Full interactive HUD in Antigravity; clean markdown sitreps in any `AGENTS.md` / `.agents/skills` IDE (Cursor, Claude Code, CLI).

---

## Default Operative Roster

Each advisor reasons strictly in first person (`"If I were in your exact position..."`) from grounded technical, historical, or scientific domains—no generic roleplay catchphrases, no scripted rivalries, and zero occult/mysticism:

| Callsign | Codename | Grounded Expertise & Worldview |
|---|---|---|
| **ASSET-01 // Tony Stark** | `MK-LXXXV` | Systems architecture, CS/AI, mechanical/aerospace & electrical engineering, materials/nanotech, applied physics. Strips sunk-cost bureaucracy for asymmetric technical leverage. |
| **ASSET-02 // Victor Von Doom** | `SOVEREIGN` | Geopolitical statecraft, autonomous robotics/cybernetics, theoretical/nuclear physics, bio-engineering, realpolitik *(strictly secular/scientific)*. Inverts power frames and rejects weak compromises. |
| **ASSET-03 // Napoleon Bonaparte** | `STRATEGOS` | Operational logistics (*corps d'armée*), mobile force concentration, ballistics/cartography, Napoleonic civil code, public finance, strategic messaging. Strikes decisive bottlenecks fast. |
| **ASSET-04 // José Rizal** | `POLYMATH` | Ophthalmic surgery/clinical diagnostics, civil surveying (*perito agrimensor*), 22-language persuasion, natural sciences, civic reform. Diagnoses root pathology and protects 10-year integrity. |

> **Custom Advisors**: Copy [`personas/TEMPLATE.md`](personas/TEMPLATE.md) to `personas/<name>.md` to add or swap operatives (e.g., Security Architect, Venture Partner, Legal Counsel).

---

## Organic Deliberation Protocol

Unlike rigid debate toys that force fake arguments on every prompt, Conclave OS enforces three worldview-driven rules:
1. **Independent Reasoning**: Each asset evaluates the problem purely from its own domain mechanics, priorities, and risk tolerance.
2. **Genuine Conflict Only**: Friction and rebuttals trigger *only* when another advisor's move genuinely clashes with that persona's principles or strategy for your scenario.
3. **Natural Convergence**: When a tactical truth is undeniable across worldviews, advisors align—surfacing both **`CONVERGENCE`** and **`FRICTION`**, followed by a **Unified 3-Step OPORD (24–72h)** and **6-Month Pre-Mortem**.

---

## Quick Start

### 1. Clone & Personalize Your Context
```bash
git clone https://github.com/DRN-X2/conclave-os.git
cd conclave-os
```
Edit [`OS/Context/brief.md`](OS/Context/brief.md) (~150 tokens) with your role, current projects, constraints, and risk profile.

### 2. Install the Antigravity Tactical HUD Plugin (Optional, Recommended)
Requires **Python 3.9+** (uses Python standard library only—zero `pip` or `npm` packages required).

**Windows (PowerShell):**
```powershell
.\scripts\install-plugin.ps1
```

**macOS / Linux:**
```bash
bash ./scripts/install-plugin.sh
```

Then open **Conclave HUD** from the Antigravity side-pane `+` menu (or run `Open Conclave HUD` in chat).

---

## Slash Commands & Token Tiers

| Command | Token Cost | Action |
|---|---|---|
| `/conclave <dilemma>` *(or `/council`)* | `1x PASS` | Convene all active personas + Convergence/Friction + 3-Step OPORD + Pre-Mortem |
| `/stark <question>` | `0.25x` | 1-on-1 direct engineering & leverage consult (loads only `stark.md`) |
| `/doom <question>` | `0.25x` | 1-on-1 statecraft, frame control & realpolitik consult (loads only `doom.md`) |
| `/bonaparte <question>` | `0.25x` | 1-on-1 logistics, timing & execution consult (loads only `napoleon.md`) |
| `/rizal <question>` | `0.25x` | 1-on-1 clinical diagnosis, ethics & long-horizon consult (loads only `rizal.md`) |
| `/reflect <correction>` | `0.1x` | Save feedback permanently into `Meta/Preferences.md` |

---

## Repository Architecture

```text
conclave-os/
├── AGENTS.md                  # Boot file (lazy-loads context to save tokens)
├── OS/
│   ├── Context/brief.md       # ~150-token operator brief
│   ├── Rules/system-rules.md  # Organic worldview & token rules
│   ├── Skills/Skills-Index.md # Command registry
│   └── CHANGELOG.md           # System evolution log
├── Meta/Preferences.md        # Learned rules from /reflect
├── Decisions/                 # Exported OPORD sitreps (YYYY-MM-DD-slug.md)
├── personas/                  # Compressed advisor specs + TEMPLATE.md
├── .agents/skills/            # Portable SKILL.md definitions
├── plugin/                    # Zero-dep Python MCP App server + Palantir HUD
└── scripts/                   # Cross-platform Antigravity plugin installers
```

## License

[MIT](LICENSE)
