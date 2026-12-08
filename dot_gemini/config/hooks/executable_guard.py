#!/usr/bin/python3
# Antigravity の PreToolUse フック。full-access でも通したくない操作だけを deny する。
# 止める対象は Claude の permissions.deny（dot_claude/modify_private_settings.json）に合わせ、
# Claude で ask にしているもののうち取り消せない git reset --hard と curl|sh も止める。
# ACP 経由では deny 以外の decision は効かないので、ask 相当のものは PolicyGuardian に任せる。
# 判定中に例外が出たら止めずに通す（フックの不具合で全ツールが止まるのを避ける）。
import fnmatch
import json
import os
import re
import shlex
import sys

EXEC_TOOLS = {"run_command", "shell"}

SECRET_PATTERNS = [
    "id_rsa*",
    "id_ed25519*",
    "*.pem",
    "*.key",
    "*_key",
    "*-key",
    "*apikey*",
    "*secret*",
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
]

HOME_TARGETS = {"/", "/*", "~", "~/", "~/*", "$HOME", "$HOME/", "$HOME/*", "${HOME}", "${HOME}/", "${HOME}/*"}

SEPARATORS = re.compile(r"\|\||&&|[;|&\n()`]|\$\(")
ENV_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
CURL_TO_SHELL = re.compile(r"\b(curl|wget)\b[^|;&]*\|\s*(sudo\s+)?(env\s+)?(ba|z|da|k|fi)?sh\b")

MANUAL = "必要ならユーザーに理由を説明し、ユーザー自身に手動で実行してもらうこと。"


def is_secret(path):
    name = os.path.basename(path.rstrip("/"))
    return any(fnmatch.fnmatchcase(name, p) for p in SECRET_PATTERNS)


def split_words(segment):
    try:
        return shlex.split(segment, comments=True)
    except ValueError:
        return segment.split()


def strip_env(words):
    while words and ENV_ASSIGN.match(words[0]):
        words = words[1:]
    return words


def check_rm(words):
    flags = "".join(w.lstrip("-") for w in words[1:] if w.startswith("-") and not w.startswith("--"))
    long_flags = {w for w in words[1:] if w.startswith("--")}
    recursive = "r" in flags or "R" in flags or "--recursive" in long_flags
    force = "f" in flags or "--force" in long_flags
    if not (recursive and force):
        return None
    for w in words[1:]:
        if w in HOME_TARGETS or os.path.expanduser(w) == os.path.expanduser("~"):
            return f"rm -rf でルートかホームを消そうとしている: {w}"
    return None


def check_git(words):
    if "reset" in words[1:] and "--hard" in words:
        return "git reset --hard は取り消せない"
    return None


def check_command(command, cwd):
    if CURL_TO_SHELL.search(command):
        return "ダウンロードしたスクリプトをそのままシェルに流している"
    for segment in SEPARATORS.split(command):
        words = strip_env(split_words(segment))
        if not words:
            continue
        head = os.path.basename(words[0])
        if head == "sudo":
            return "sudo は使わない"
        if head == "rm":
            reason = check_rm(words)
            if reason:
                return reason
        if head == "git":
            reason = check_git(words)
            if reason:
                return reason
        for w in words[1:]:
            token = w.lstrip("<>")
            if not token or token.startswith("-"):
                continue
            if is_secret(token) and ("/" in token or os.path.exists(os.path.join(cwd, token))):
                return f"秘密情報を含むファイルに触れている: {token}"
    return None


PATH_KEY = re.compile(r"path|file|uri|dir", re.I)
CONTENT_KEY = re.compile(r"content|code|text|instruction|description", re.I)


def path_values(value, key=""):
    if isinstance(value, str):
        if PATH_KEY.search(key) and not CONTENT_KEY.search(key):
            yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from path_values(v, str(k))
    elif isinstance(value, list):
        for v in value:
            yield from path_values(v, key)


def check_file_tool(args):
    for v in path_values(args):
        if is_secret(v):
            return f"秘密情報を含むファイルに触れている: {v}"
    return None


def decide(payload):
    call = payload.get("toolCall") or {}
    name = call.get("name") or ""
    args = call.get("args") or {}
    cwd = (payload.get("workspacePaths") or [os.getcwd()])[0]
    if name in EXEC_TOOLS:
        return check_command(str(args.get("CommandLine") or ""), cwd)
    return check_file_tool(args)


def main():
    try:
        reason = decide(json.load(sys.stdin))
    except Exception as e:
        print(f"guard.py: {e!r}", file=sys.stderr)
        reason = None
    if reason:
        print(json.dumps({"decision": "deny", "reason": f"{reason}。{MANUAL}"}, ensure_ascii=False))
    else:
        print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
