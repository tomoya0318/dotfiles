<!-- SEMBLE_START -->
## コードと文書の探し方

- コードの実装箇所を探すときは、まず `semble` の `mcp__semble__search` を使い、返ったファイルと行を直接読む。同じ内容を grep で探し直さない。MCP が使えない環境では `semble search "<query>" <repo>` を使う。
- 文字列の全出現箇所が要るとき（改名した関数の呼び出し元など）は `rg` を使う。
- Markdown は semble でなく、索引と `rg` で探す。約 200 行以上の文書は全文を読まず、見出しを探して（`rg -n '^#{1,3} '`）必要な範囲だけ読む。
- 変更のないファイルを、同じセッションで全文読み直さない。
<!-- SEMBLE_END -->

<!-- T3_CODE_FORK_START -->
## T3 Code の fork

T3 Code で「forkして」と頼まれたら、会話スレッドの分岐を意味する。`delegate_task`、subagent、`t3_thread_launch`、`create_threads` で代用しない。

- 現在のスレッドは T3 の `t3_thread_transfer` を `action: "fork"` で呼んで分岐する。分岐点の指定がなければ `sourcePoint` を省き、既定の最新の安定した時点を使う。
- fork 先を作っただけでは作業を始めない。fork 先で作業を続ける依頼もあるときに限り、その依頼を fork 先へ送る。
- fork 機能が使えないときは subagent で代用せず、使えないことを伝える。
- fork 先をユーザーに伝えるときは、T3 が返した thread link をそのまま示す。
<!-- T3_CODE_FORK_END -->
