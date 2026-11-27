#!/usr/bin/env python3
"""
Conclave OS — Zero-Dependency MCP App Server (SEP-1865 / Antigravity UI).
Runs over stdio JSON-RPC 2.0 using Python 3 stdlib only. Zero external API calls;
all intelligence runs through the operator's active Antigravity chat model.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

APP_URI = "ui://conclave/hud.html"
PLUGIN_ROOT = Path(__file__).resolve().parent
HUD_PATH = PLUGIN_ROOT / "hud.html"

DEFAULT_ASSETS_META = [
    {
        "id": "stark",
        "callsign": "ASSET-01 // TONY STARK",
        "codename": "MK-LXXXV",
        "domain": "SYSTEMS / CS-AI / APPLIED PHYSICS",
    },
    {
        "id": "doom",
        "callsign": "ASSET-02 // VICTOR VON DOOM",
        "codename": "SOVEREIGN",
        "domain": "STATECRAFT / CYBERNETICS / REALPOLITIK",
    },
    {
        "id": "napoleon",
        "callsign": "ASSET-03 // NAPOLEON BONAPARTE",
        "codename": "STRATEGOS",
        "domain": "LOGISTICS / FORCE / CIVIL CODE",
    },
    {
        "id": "rizal",
        "callsign": "ASSET-04 // JOSE RIZAL",
        "codename": "POLYMATH",
        "domain": "DIAGNOSTICS / SURVEYING / CIVIC ETHICS",
    },
]


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class StateStore:
    def __init__(self, data_dir: Path) -> None:
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.decisions_dir = self.data_dir / "decisions"
        self.decisions_dir.mkdir(parents=True, exist_ok=True)
        self.state_file = self.data_dir / "conclave_state.json"
        self.state = self._load()

    def _default_state(self) -> Dict[str, Any]:
        return {
            "prefs": {
                "mode": "SITREP",
                "target": "ALL",
                "draft": "",
            },
            "active": None,
            "comms": [],
            "history": [],
            "defaultAssets": DEFAULT_ASSETS_META,
            "updatedAt": utc_now(),
        }

    def _load(self) -> Dict[str, Any]:
        if self.state_file.exists():
            try:
                data = json.loads(self.state_file.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    base = self._default_state()
                    base.update(data)
                    base["defaultAssets"] = DEFAULT_ASSETS_META
                    return base
            except Exception:
                pass
        return self._default_state()

    def save(self) -> None:
        self.state["updatedAt"] = utc_now()
        tmp = self.state_file.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.state_file)

    def record_deliberation(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        entry_id = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        mission = str(payload.get("mission", "")).strip()
        mode = str(payload.get("mode", self.state["prefs"].get("mode", "SITREP"))).upper()
        record = {
            "id": entry_id,
            "timestamp": utc_now(),
            "mission": mission,
            "mode": mode,
            "assets": payload.get("assets", []),
            "convergence": payload.get("convergence", ""),
            "friction": payload.get("friction", ""),
            "opord": payload.get("opord", []),
            "premortem": payload.get("premortem", ""),
        }
        self.state["active"] = record
        self.state["comms"] = []
        history: List[Dict[str, Any]] = self.state.get("history", [])
        history.insert(0, record)
        self.state["history"] = history[:25]
        self.save()
        return self.snapshot()

    def record_comms(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        msg = {
            "timestamp": utc_now(),
            "target": str(payload.get("target", "ALL")).upper(),
            "query": str(payload.get("query", "")).strip(),
            "response": str(payload.get("response", "")).strip(),
        }
        comms: List[Dict[str, Any]] = self.state.get("comms", [])
        comms.append(msg)
        self.state["comms"] = comms[-40:]
        self.save()
        return self.snapshot()

    def export_markdown(self, custom_dir: str = "") -> Dict[str, Any]:
        active = self.state.get("active")
        if not active:
            return {"ok": False, "error": "No active deliberation to export."}

        date_prefix = dt.datetime.now().strftime("%Y-%m-%d")
        slug_raw = re.sub(r"[^a-z0-9]+", "-", active.get("mission", "sitrep").lower()).strip("-")
        slug = (slug_raw[:42] or "sitrep").strip("-")
        filename = f"{date_prefix}-{slug}.md"

        lines = [
            f"# OPORD // {active.get('mission', 'Untitled Mission')}",
            "",
            f"- **Timestamp**: `{active.get('timestamp', '')}`",
            f"- **Mode**: `{active.get('mode', 'SITREP')}`",
            "",
            "## Asset Assessments",
        ]
        for a in active.get("assets", []):
            lines.extend([
                f"### {a.get('callsign', a.get('id', 'ASSET'))} [{a.get('codename', '')}]",
                f"> \"{a.get('stance', '')}\"",
                "",
                f"- **Diagnosis**: {a.get('diagnosis', '')}",
                "- **Exact Move**:",
            ])
            for idx, step in enumerate(a.get("exactMove", []), 1):
                lines.append(f"  {idx}. {step}")
            lines.append(f"- **Trap to Avoid**: {a.get('trapToAvoid', '')}")
            lines.append("")

        lines.extend([
            "## Synthesis",
            f"- **Convergence**: {active.get('convergence', '')}",
            f"- **Friction**: {active.get('friction', '')}",
            f"- **6-Month Pre-Mortem**: {active.get('premortem', '')}",
            "",
            "## Unified 3-Step OPORD",
        ])
        for idx, item in enumerate(active.get("opord", []), 1):
            owner = f" ({item.get('owner')})" if item.get("owner") else ""
            lines.append(f"{idx}. **{item.get('phase', f'STEP 0{idx}')}**{owner}: {item.get('action', '')}")

        if self.state.get("comms"):
            lines.extend(["", "## Direct Interrogation Log"])
            for c in self.state["comms"]:
                lines.append(f"- **[{c.get('target')}] Q**: {c.get('query')}")
                lines.append(f"  - **A**: {c.get('response')}")

        md_text = "\n".join(lines) + "\n"

        # Save to workspace Decisions/ if available, else plugin data dir
        target_dir = Path(custom_dir) if custom_dir else Path.cwd() / "Decisions"
        if not target_dir.exists():
            target_dir = self.decisions_dir
        target_dir.mkdir(parents=True, exist_ok=True)
        out_path = target_dir / filename
        out_path.write_text(md_text, encoding="utf-8")
        return {"ok": True, "path": str(out_path), "markdown": md_text}

    def snapshot(self) -> Dict[str, Any]:
        return {
            "prefs": self.state.get("prefs", {}),
            "active": self.state.get("active"),
            "comms": self.state.get("comms", []),
            "history": [
                {
                    "id": h.get("id"),
                    "timestamp": h.get("timestamp"),
                    "mission": h.get("mission", "")[:90],
                    "mode": h.get("mode", "SITREP"),
                }
                for h in self.state.get("history", [])
            ],
            "defaultAssets": DEFAULT_ASSETS_META,
            "updatedAt": self.state.get("updatedAt"),
        }


PANE_META = {
    "ui": {"resourceUri": APP_URI, "visibility": ["model", "app"]},
    "com.google.antigravity/ui": {
        "entrypoints": [
            {"type": "aux_pane", "title": "Conclave HUD"},
            {"type": "global", "title": "Conclave OS"},
        ]
    },
}

MODEL_RENDER_META = {
    "ui": {"resourceUri": APP_URI, "visibility": ["model"]},
    "com.google.antigravity/ui": {
        "entrypoints": [
            {"type": "aux_pane", "title": "Conclave HUD"},
        ]
    },
}

APP_ONLY_META = {
    "ui": {"visibility": ["app"]},
}


def build_tools() -> List[Dict[str, Any]]:
    return [
        {
            "name": "open_conclave_hud",
            "title": "Open Conclave OS HUD",
            "description": "Opens the Conclave OS Palantir-style tactical HUD in the side pane.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "draft": {"type": "string", "description": "Optional scenario text to prefill."}
                },
            },
            "_meta": PANE_META,
        },
        {
            "name": "conclave_render",
            "title": "Render Conclave Deliberation",
            "description": "Updates the Conclave OS tactical HUD with a full multi-perspective deliberation, organic convergence/friction analysis, 3-step OPORD, and pre-mortem.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "mission": {"type": "string"},
                    "mode": {"type": "string", "enum": ["SITREP", "FULL"]},
                    "assets": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "callsign": {"type": "string"},
                                "codename": {"type": "string"},
                                "domain": {"type": "string"},
                                "stance": {"type": "string"},
                                "diagnosis": {"type": "string"},
                                "exactMove": {"type": "array", "items": {"type": "string"}},
                                "trapToAvoid": {"type": "string"},
                            },
                            "required": ["id", "callsign", "stance", "diagnosis", "exactMove", "trapToAvoid"],
                        },
                    },
                    "convergence": {"type": "string"},
                    "friction": {"type": "string"},
                    "opord": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "phase": {"type": "string"},
                                "owner": {"type": "string"},
                                "action": {"type": "string"},
                            },
                            "required": ["phase", "action"],
                        },
                    },
                    "premortem": {"type": "string"},
                },
                "required": ["mission", "assets", "convergence", "friction", "opord", "premortem"],
            },
            "_meta": MODEL_RENDER_META,
        },
        {
            "name": "conclave_comms",
            "title": "Log Direct Asset Interrogation",
            "description": "Appends a 1-on-1 or follow-up advisor response to the Conclave HUD Direct Comms log.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "target": {"type": "string", "description": "Asset target e.g. STARK, DOOM, BONAPARTE, RIZAL, or ALL"},
                    "query": {"type": "string"},
                    "response": {"type": "string"},
                },
                "required": ["target", "query", "response"],
            },
            "_meta": MODEL_RENDER_META,
        },
        {
            "name": "app_get_state",
            "title": "Get HUD State",
            "description": "App-only state fetch.",
            "inputSchema": {"type": "object", "properties": {}},
            "_meta": APP_ONLY_META,
        },
        {
            "name": "app_update_prefs",
            "title": "Update HUD Preferences",
            "description": "App-only preference persistence.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "mode": {"type": "string"},
                    "target": {"type": "string"},
                    "draft": {"type": "string"},
                },
            },
            "_meta": APP_ONLY_META,
        },
        {
            "name": "app_load_history",
            "title": "Load History Sitrep",
            "description": "App-only history loader.",
            "inputSchema": {
                "type": "object",
                "properties": {"id": {"type": "string"}},
                "required": ["id"],
            },
            "_meta": APP_ONLY_META,
        },
        {
            "name": "app_export_opord",
            "title": "Export OPORD Markdown",
            "description": "App-only markdown exporter.",
            "inputSchema": {"type": "object", "properties": {}},
            "_meta": APP_ONLY_META,
        },
        {
            "name": "app_reset",
            "title": "Reset Chamber",
            "description": "App-only chamber reset.",
            "inputSchema": {"type": "object", "properties": {}},
            "_meta": APP_ONLY_META,
        },
    ]


def handle_tool_call(store: StateStore, name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    if name == "open_conclave_hud":
        if args.get("draft"):
            store.state["prefs"]["draft"] = str(args["draft"])
            store.save()
        snap = store.snapshot()
        return {
            "content": [{"type": "text", "text": "Conclave OS HUD opened."}],
            "structuredContent": snap,
        }

    if name == "conclave_render":
        snap = store.record_deliberation(args)
        return {
            "content": [{"type": "text", "text": f"Conclave deliberation locked into HUD ({len(args.get('assets', []))} assets)."}],
            "structuredContent": snap,
        }

    if name == "conclave_comms":
        snap = store.record_comms(args)
        return {
            "content": [{"type": "text", "text": f"Direct Comms [{args.get('target', 'ALL')}] logged to HUD."}],
            "structuredContent": snap,
        }

    if name == "app_get_state":
        snap = store.snapshot()
        return {"content": [{"type": "text", "text": "OK"}], "structuredContent": snap}

    if name == "app_update_prefs":
        for k in ("mode", "target", "draft"):
            if k in args and args[k] is not None:
                store.state["prefs"][k] = str(args[k])
        store.save()
        snap = store.snapshot()
        return {"content": [{"type": "text", "text": "OK"}], "structuredContent": snap}

    if name == "app_load_history":
        target_id = str(args.get("id", ""))
        for item in store.state.get("history", []):
            if item.get("id") == target_id:
                store.state["active"] = item
                store.state["comms"] = []
                store.save()
                break
        snap = store.snapshot()
        return {"content": [{"type": "text", "text": "OK"}], "structuredContent": snap}

    if name == "app_export_opord":
        res = store.export_markdown()
        return {"content": [{"type": "text", "text": json.dumps(res)}], "structuredContent": res}

    if name == "app_reset":
        store.state["active"] = None
        store.state["comms"] = []
        store.state["prefs"]["draft"] = ""
        store.save()
        snap = store.snapshot()
        return {"content": [{"type": "text", "text": "OK"}], "structuredContent": snap}

    return {
        "isError": True,
        "content": [{"type": "text", "text": f"Unknown tool: {name}"}],
    }


def send_msg(obj: Dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Conclave OS MCP App Server")
    parser.add_argument("--data-dir", default=str(PLUGIN_ROOT / "data"))
    args, _ = parser.parse_known_args()

    html_override = os.environ.get("CONCLAVE_HUD_HTML", "")
    hud_file = Path(html_override) if html_override else HUD_PATH
    store = StateStore(Path(args.data_dir))

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue

        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        # Notifications have no id
        if msg_id is None:
            continue

        try:
            if method == "initialize":
                client_proto = params.get("protocolVersion", "2025-03-26")
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "protocolVersion": client_proto,
                        "capabilities": {
                            "tools": {"listChanged": False},
                            "resources": {"subscribe": False, "listChanged": False},
                        },
                        "serverInfo": {"name": "conclave-os", "version": "0.1.0"},
                    },
                })
            elif method == "ping":
                send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
            elif method == "resources/list":
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "resources": [
                            {
                                "uri": APP_URI,
                                "name": "Conclave OS Tactical HUD",
                                "description": "Palantir-style multi-perspective decision console",
                                "mimeType": "text/html;profile=mcp-app",
                                "_meta": {"ui": {"prefersBorder": False}},
                            }
                        ]
                    },
                })
            elif method == "resources/templates/list":
                send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"resourceTemplates": []}})
            elif method == "resources/read":
                uri = params.get("uri", "")
                if uri != APP_URI:
                    send_msg({
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "error": {"code": -32602, "message": f"Unknown resource URI: {uri}"},
                    })
                else:
                    html_text = hud_file.read_text(encoding="utf-8") if hud_file.exists() else "<h1>HUD missing</h1>"
                    send_msg({
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": {
                            "contents": [
                                {
                                    "uri": APP_URI,
                                    "mimeType": "text/html;profile=mcp-app",
                                    "text": html_text,
                                    "_meta": {"ui": {"prefersBorder": False}},
                                }
                            ]
                        },
                    })
            elif method == "tools/list":
                send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": build_tools()}})
            elif method == "tools/call":
                t_name = params.get("name", "")
                t_args = params.get("arguments") or {}
                res = handle_tool_call(store, t_name, t_args)
                send_msg({"jsonrpc": "2.0", "id": msg_id, "result": res})
            else:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                })
        except Exception as exc:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32603, "message": str(exc)},
            })


if __name__ == "__main__":
    main()
