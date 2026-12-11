# 常用 Brewfile (chezmoi source 内で管理。~/ には展開しない)
# chezmoi apply で自動適用される (.chezmoiscripts/darwin/run_onchange_after_20_brew-bundle.sh.tmpl)
# 手動適用: brew bundle --file=~/.local/share/chezmoi/Brewfile
# 同期(未宣言を削除): brew bundle --file=~/.local/share/chezmoi/Brewfile cleanup --force

# --- CLI ツール ---
brew "mise"
brew "git"
brew "tree"
brew "jq"
# skills/ の一部スクリプトが bash 4.4+ を要求する。3.2 の macOS 標準版では動かない
brew "bash"
brew "coreutils"
brew "ffmpeg"
brew "poppler"
brew "wireguard-tools"

# --- Cask: ターミナル ---
cask "ghostty"

# --- Cask: AI エージェント ---
# agy の自動更新は無効になり、brew upgrade で更新する
cask "antigravity-cli"

# --- Cask: エディタ ---
cask "visual-studio-code"

# --- Cask: ノート/ドキュメント ---
cask "obsidian"

# --- Cask: 仮想化/コンテナ ---
cask "orbstack"

# --- Cask: ネットワーク ---
cask "tailscale-app"

# --- Cask: パスワード管理 ---
cask "1password-cli"

# --- Cask: Mac 拡張 ---
cask "karabiner-elements"
cask "codexbar"

# --- Cask: 文書/組版 ---
cask "mactex"

# --- Cask: フォント ---
cask "font-udev-gothic-nf"
