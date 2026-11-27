#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${HOME}/.gemini/config/plugins/conclave-os"

echo "[CONCLAVE-OS] Syncing plugin bundle to ${TARGET_DIR} ..."
mkdir -p "${TARGET_DIR}/assets" "${TARGET_DIR}/skills" "${TARGET_DIR}/personas"

cp -f "${REPO_ROOT}/plugin/plugin.json" "${TARGET_DIR}/"
cp -f "${REPO_ROOT}/plugin/mcp_config.json" "${TARGET_DIR}/"
cp -f "${REPO_ROOT}/plugin/server.py" "${TARGET_DIR}/"
cp -f "${REPO_ROOT}/plugin/hud.html" "${TARGET_DIR}/"
cp -f "${REPO_ROOT}/plugin/assets/logo.svg" "${TARGET_DIR}/assets/logo.svg"
cp -Rf "${REPO_ROOT}/.agents/skills/"* "${TARGET_DIR}/skills/"
cp -f "${REPO_ROOT}/personas/"*.md "${TARGET_DIR}/personas/"

chmod +x "${TARGET_DIR}/server.py"
echo "[CONCLAVE-OS] Installed cleanly. Open Antigravity side pane '+' -> 'Conclave HUD' or run /conclave."
