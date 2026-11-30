#!/usr/bin/env python3
"""Small, offline disclosure tripwire for the public publication repository."""
import argparse
import re
import subprocess
import sys

ALLOWED = {
    "README.md", "DIRECTION.md", "STATUS.md", "COMMERCIAL_RESISTANCE.md",
    "LICENSE-DOCS.md", "AGENTS.md", "tools/check_public.py",
    ".github/workflows/public-privacy.yml",
}
RULES = {
    "email-address": r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    "local-path": r"(?i)(?:/(?:home|Users|mnt|var/lib)/[^\s`'\"<>]+|\b[A-Z]:\\[^\s`'\"<>]+)",
    "private-repository": r"(?i)agentic-metabolism[-]private\b",
    "private-service-link": r"(?i)https?://(?:mail\.google\.com|drive\.google\.com|docs\.google\.com|chatgpt\.com/(?:c|space)/|[^/\s]+\.ts\.net)(?:[/:?#]|\b)",
    "private-network-ip": r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b",
    "key-material": r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----",
    "token-shape": r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9_-]{20,})\b",
    "raw-mail-header": r"(?im)^(?:Delivered-To|Return-Path|Authentication-Results|Message-ID|DKIM-Signature):\s*\S",
    "suspicious-query-field": r"(?i)[?&](?:access_token|api_key|session_token|password|cid|lid|vid|ofid)=[^\s&#]+",
}


def findings(path, data):
    if path not in ALLOWED:
        return [(0, "unreviewed-path")]
    try:
        body = data.decode("utf-8")
    except UnicodeDecodeError:
        return [(0, "non-utf8")]
    if "\x00" in body:
        return [(0, "binary-content")]
    return [(body.count("\n", 0, m.start()) + 1, name)
            for name, pattern in RULES.items() for m in re.finditer(pattern, body)]


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


def entries(tree):
    raw = git("ls-tree", "-rz", tree) if tree else git("ls-files", "--stage", "-z")
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        mode, kind_or_oid, oid_or_stage = meta.decode("ascii").split()
        path = path.decode("utf-8")
        if tree:
            if kind_or_oid != "blob":
                yield path, None
                continue
            oid = oid_or_stage
        else:
            if oid_or_stage != "0":
                yield path, None
                continue
            oid = kind_or_oid
        yield path, git("cat-file", "blob", oid) if mode in {"100644", "100755"} and path in ALLOWED else None


def self_test():
    cases = {
        "email-address": "demo" + "@example.invalid",
        "local-path": "/" + "home/demo/notes",
        "private-repository": "agentic-metabolism" + "-private",
        "private-service-link": "https://" + "mail.google.com/mail/",
        "private-network-ip": "192." + "168.10.20",
        "key-material": "-----BEGIN " + "PRIVATE KEY-----",
        "token-shape": "gh" + "p_" + "X" * 24,
        "raw-mail-header": "Return-" + "Path: example",
        "suspicious-query-field": "https://example.invalid/?" + "cid=123",
    }
    for name, sample in cases.items():
        if (1, name) not in findings("README.md", sample.encode()):
            raise ValueError("missed synthetic rule: " + name)
    assert not findings("README.md", b"Public policy reference and AM-CR-001.")
    assert findings("raw.csv", b"example") == [(0, "unreviewed-path")]
    assert findings("README.md", b"\xff") == [(0, "non-utf8")]
    assert findings("README.md", b"\0") == [(0, "binary-content")]
    print("PASS: 13 synthetic controls")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--tree", metavar="REV", help="scan a committed tree")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    count = 0
    failed = False
    for path, data in entries(args.tree):
        count += 1
        issues = findings(path, data) if data is not None else [(0, "unreviewed-path-or-mode")]
        for line, rule in issues:
            # Only emit categories and approved paths, never matching data or unknown filenames.
            label = path if path in ALLOWED else "[unreviewed path]"
            print(f"REVIEW {label}:{line} {rule}")
            failed = True
    if not count:
        print("REVIEW empty tree/index")
        failed = True
    print(f"{'REVIEW REQUIRED' if failed else 'PASS (heuristic only)'}: {count} tracked entries")
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError):
        print("REVIEW: unable to inspect candidate; do not publish", file=sys.stderr)
        sys.exit(2)
