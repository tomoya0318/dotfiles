---
name: personal-wiki
description: 個人用 Wiki（~/dev/llm-wiki/personal-llm-wiki）を検索・追記する。「personal に残して」「personal-llm-wiki を引いて」「個人 Wiki に書いて」など、明示的に求められたときだけ使う。
---

# Personal Wiki

個人環境・道具・日常の開発ワークフローについて、確認済みの事実と判断を管理する Wiki（`~/dev/llm-wiki/personal-llm-wiki`）を扱う。

## 境界（置かないもの）

- **業務固有の知見**: 書かない（会社の文脈なしで公開出典から裏が取れる一般知見のみ可）
- **特定プロジェクト固有の設計判断**: 各プロジェクトの ADR に置く
- **研究上の論文・主張・実験**: `~/dev/llm-wiki/research/` に置く

## 検索するとき

1. まず `notes/index.md`・`decisions/index.md`・`concepts/index.md` の `summary` を読み、候補ページだけを開く。
2. `status: draft` と `inbox/` は未検証の前提で扱い、事実の根拠として引用しない。
3. 参照したページは `notes/<file>.md:<line>` の形で根拠を示す。

## 追記するとき

1. 同じ話題の既存ページを索引・検索で確認し、あれば新規作成せず更新して `updated` を進める。
2. 原則として直接正規ページ（手順・ハマりどころは `notes/`、選定理由は `decisions/`、用語は `concepts/`）へ書く。急ぐメモだけ `inbox/YYYY-MM-DD-<slug>.md` に落としてよい。
3. 確認済みと未確認を分ける。実環境や公式文書で確かめていない内容は `status: draft` にし、`status: verified` にするときは `verified.date` と `verified.how`（環境・バージョン付き）を必ず書く。
4. 本文は日本語、frontmatter のキーと列挙値は英語、ファイル名は小文字の英語 slug にする。

### `notes/` の最小 frontmatter

```yaml
---
type: note
status: verified # 未検証なら draft（verified のときのみ verified を記入）
created: YYYY-MM-DD
updated: YYYY-MM-DD
title: "ページのタイトル"
summary: "索引に並んだときに他と区別できる 1 行要約"
aliases: []
tags: []
sources: []
verified:
  date: YYYY-MM-DD
  how: "確認した環境・バージョン・手順"
relations: {}
---
```

詳細な種別仕様・関係名・例外規約が必要なときだけ、Wiki 内の `schema.md` と `agent-protocol.md` を読む。

## 終える前

```sh
cd ~/dev/llm-wiki/personal-llm-wiki && mise run fix
```

`mise run fix`（または `uv run tools/lint.py --fix`）で索引を再生成し、エラー 0 件にしてから終える。コミットは個人身元で行う（指示がなければ自動コミットしない）。
