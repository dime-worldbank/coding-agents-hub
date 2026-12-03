#!/usr/bin/env python3
"""List what the user typed in past agent sessions, oldest first.

Usage:
    python3 user_messages.py <file or folder> [more files or folders] [--max-chars 600] [--contains WORD]

Reads session logs and prints only the messages the user wrote, with the date
and a short session id. Tool output, the agent's replies and system text are
left out, which makes long logs short enough to read. Points where the user
interrupted the agent are marked. Entries that begin with "<" are treated as
text added by the tool and skipped.

Understands:
  - Claude Code session logs (*.jsonl, one JSON object per line)
  - VS Code chat exports (*.json with a "requests" list)
  - plain text or Markdown files, which are printed as they are (shortened)

Nothing is written or changed. Standard library only.
"""
import json
import os
import sys


def typed_text(content):
    """The text a user typed, or None if the entry is tool output or system text."""
    if isinstance(content, str):
        text = content
    elif isinstance(content, list):
        parts = [p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "text"]
        if not parts:
            return None
        text = "\n".join(parts)
    else:
        return None
    text = text.strip()
    if text.startswith("[Request interrupted"):
        return "[the user interrupted the agent here]"
    if not text or text.startswith("<"):
        return None  # text added by the tool, not typed by the user
    return text


def from_jsonl(path):
    out = []
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if entry.get("type") != "user" or entry.get("isMeta"):
                continue
            text = typed_text((entry.get("message") or {}).get("content"))
            if text:
                out.append((str(entry.get("timestamp", ""))[:10], text))
    return out


def from_json(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        try:
            data = json.load(handle)
        except ValueError:
            return []
    out = []
    for request in data.get("requests", []) if isinstance(data, dict) else []:
        message = request.get("message") or {}
        text = message.get("text") if isinstance(message, dict) else None
        if text and text.strip():
            stamp = request.get("timestamp")
            date = ""
            if isinstance(stamp, (int, float)):
                import datetime
                date = datetime.datetime.fromtimestamp(stamp / 1000).strftime("%Y-%m-%d")
            out.append((date, text.strip()))
    return out


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    max_chars, contains, paths = 600, None, []
    i = 0
    while i < len(args):
        if args[i] == "--max-chars":
            max_chars = int(args[i + 1]); i += 2
        elif args[i] == "--contains":
            contains = args[i + 1].lower(); i += 2
        else:
            paths.append(args[i]); i += 1

    files = []
    for path in paths:
        if os.path.isdir(path):
            for name in sorted(os.listdir(path)):
                if name.endswith((".jsonl", ".json", ".md", ".txt")):
                    files.append(os.path.join(path, name))
        elif os.path.exists(path):
            files.append(path)
        else:
            print("Not found: " + path, file=sys.stderr)

    sessions = []
    for path in files:
        if path.endswith(".jsonl"):
            messages = from_jsonl(path)
        elif path.endswith(".json"):
            messages = from_json(path)
        else:
            with open(path, encoding="utf-8", errors="replace") as handle:
                messages = [("", handle.read().strip())]
        if contains:
            messages = [m for m in messages if contains in m[1].lower()]
        if messages:
            first = min((m[0] for m in messages if m[0]), default="")
            sessions.append((first, path, messages))

    sessions.sort(key=lambda s: (s[0], s[1]))
    total = 0
    for number, (first, path, messages) in enumerate(sessions, 1):
        print("=== Session %d | %s | %s | %d user message(s)" % (number, first or "no date", os.path.basename(path), len(messages)))
        for date, text in messages:
            total += 1
            short = text if len(text) <= max_chars else text[:max_chars].rstrip() + " [...]"
            print("- " + short.replace("\n", "\n  "))
        print()
    print("%d session(s) with user messages, %d message(s) in all, from %d file(s) read." % (len(sessions), total, len(files)))
    if not sessions:
        print("No user messages found. Check the path, or ask the user where their chat logs or exports are.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
