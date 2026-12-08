# 研究サーバ (Ubuntu) の zsh 環境

研究室の共有サーバ（brain-2 など、Ubuntu）で、Mac と同じ zsh 環境を使うための手順。
2026-12 に Nix + Home Manager の構成（`nix/`）から移した。

## 何をどこから入れるか

| もの | 入れ方 | sudo |
|---|---|---|
| zsh 本体 | `apt install zsh` | 要る |
| ログインシェルの切り替え | `chsh -s /usr/bin/zsh` | 要らない |
| zsh-autosuggestions・zsh-syntax-highlighting | chezmoi の external（`.chezmoiexternal.toml`） | 要らない |
| starship・fzf・chezmoi | mise（`dot_config/mise/config.toml.tmpl` の Mac と共通の節） | 要らない |
| `.zshrc`・`.zshenv`・`starship.toml` | chezmoi（Mac と同じファイル） | 要らない |

- Linuxbrew は使わない。研究サーバの方針（各自の道具は mise でホームに入れる）に合わせる
- サーバに展開するのは上の表のものだけ。`.chezmoiignore` の Mac 以外の節が許可リストになっていて、
  Claude/Codex の設定、git の設定（1Password の署名が前提）、共通のスクリプト（skills・tools・herdr）は入らない

## 初回の手順

```bash
# 1. zsh を入れる（管理者）
sudo apt install zsh

# 2. chezmoi を入れて dotfiles を取る（mise は apt で入っている前提）
#    まだ bash で、.bashrc に mise の初期化がないので、この画面だけ mise を有効にして PATH を通す
eval "$(mise activate bash)"
mise use -g chezmoi
chezmoi init https://github.com/tomoya0318/dotfiles.git   # ssh の agent がなくても取れるよう https で

# 3. 展開される中身を見てから適用する
chezmoi managed          # zsh まわりだけが並ぶことを確かめる
chezmoi diff
chezmoi apply

# 4. mise の道具（starship・fzf）を入れる
mise install

# 5. ログインシェルを zsh にし、新しい ssh でつなぎ直して確かめる
chsh -s /usr/bin/zsh
```

- Ghostty から ssh するなら、Mac 側で `infocmp -x | ssh <host> -- tic -x -` を一度実行して terminfo を送る

## 更新

```bash
chezmoi update   # git pull + apply
mise upgrade     # starship・fzf・chezmoi を最新に
```

プラグインの版は `.chezmoiexternal.toml` の URL のタグで固定している。上げるときはタグを書き換えて apply する。

## 確かめ方（Linux のコンテナで）

Mac の OrbStack で、Ubuntu のコンテナにこのリポジトリを読み取り専用でマウントし、
zsh を apt で入れたユーザーで `chezmoi apply` → `mise install` → `zsh -i` を実行すると、サーバと同じ状態を試せる。
`chezmoi managed` に zsh まわり以外が出ないこと、zsh の起動でエラーが出ないことを見る。
