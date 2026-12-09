#!/bin/sh
# ~/.claude.json は Claude Code のランタイム状態ファイルで、セッション状態や
# 履歴が同居しているため chezmoi がファイルごと管理するには向かない。
# ここでは chezmoi apply のたびに「必要なキーだけ」を冪等に強制する。
#   autoUpdates            : バックグラウンド自動更新を有効に保つ
#   mcpServers.semble.alwaysLoad : semble のツールスキーマを常駐させる
#   mcpServers.chrome-devtools   : chrome-devtools-mcp を pnpm dlx で起動する user スコープの MCP
# 2つ目のアカウント (~/.claude-sub/.claude.json) はアカウント情報が入るので symlink にできない。
# mcpServers だけを ~/.claude.json から写す。
set -eu
command -v jq >/dev/null 2>&1 || { echo "chezmoi: jq がないので ~/.claude.json をスキップ" >&2; exit 0; }
tmp="$(mktemp "${TMPDIR:-/tmp}/claude-json.XXXXXX")"
trap 'rm -f "$tmp"' EXIT

write_if_changed() {
  if ! cmp -s "$1" "$tmp"; then
    cat "$tmp" > "$1"
    echo "chezmoi: $2"
  fi
}

f="$HOME/.claude.json"
[ -f "$f" ] || exit 0
jq '
  .autoUpdates = true
  | if (.mcpServers.semble) then .mcpServers.semble.alwaysLoad = true else . end
  | .mcpServers["chrome-devtools"] = {type: "stdio", command: "pnpm", args: ["dlx", "chrome-devtools-mcp@latest"], env: {}}
' "$f" > "$tmp"
write_if_changed "$f" "~/.claude.json の autoUpdates / mcpServers を更新した"

sub="$HOME/.claude-sub/.claude.json"
[ -f "$sub" ] || exit 0
jq --slurpfile main "$f" '
  .autoUpdates = true
  | .mcpServers = ($main[0].mcpServers // {})
' "$sub" > "$tmp"
write_if_changed "$sub" "~/.claude-sub/.claude.json の mcpServers を ~/.claude.json に揃えた"
