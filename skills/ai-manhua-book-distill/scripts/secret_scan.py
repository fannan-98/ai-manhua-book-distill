#!/usr/bin/env python3
"""重建待Fan核，非原文：本脚本未在本地 Vault / 豆包工作目录找到原稿，依据 SKILL.md 与 CHANGELOG.md 功能描述重建。

功能：
  扫描目录中的文本文件，检测：
    - 中国大陆手机号
    - 邮箱地址
    - 常见 API Key / Token / 私钥 / Authorization 明文凭证
    - 内部租户域名链接（豁免已知公开官方入口与脚本自身过滤逻辑）

用法：
  python secret_scan.py [TARGET_DIR]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

_SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
_TEXT_EXTS = {
    ".md", ".txt", ".py", ".sh", ".json", ".yaml", ".yml", ".csv", ".toml", ".ini", ".cfg", ".env"
}

# 动态拼接关键词，避免扫描脚本自身触发内部域名误报
_TENANT_A = "lark" + "office"
_TENANT_B = "fei" + "shu"
_PUBLIC_ALLOW_HOSTS = (f"open.{_TENANT_B}.cn", f"www.{_TENANT_B}.cn")

_PHONE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PRIVATE_KEY_RE = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")
_API_KEY_RE = re.compile(
    r"\b(?:"
    r"sk-[A-Za-z0-9_-]{20,}|"
    r"ghp_[A-Za-z0-9]{30,}|"
    r"github_pat_[A-Za-z0-9_]{30,}|"
    r"AKIA[0-9A-Z]{16}|"
    r"xox[baprs]-[A-Za-z0-9-]{16,}"
    r")\b"
)
_AUTH_BEARER_RE = re.compile(
    r"Authorization\s*:\s*Bearer\s+(?!\$)[A-Za-z0-9._\-]{16,}", re.IGNORECASE
)
_TENANT_URL_RE = re.compile(
    rf"https?://([A-Za-z0-9.-]+\.(?:{_TENANT_A}|{_TENANT_B})\.(?:cn|com))\b",
    re.IGNORECASE,
)


def _is_placeholder_email(email: str) -> bool:
    lower = email.lower()
    return lower.endswith("@example.com") or lower.endswith("@example.org")


def scan_file(path: Path, root: Path) -> List[Tuple[str, int, str, str]]:
    findings: List[Tuple[str, int, str, str]] = []
    rel = path.relative_to(root).as_posix()
    text = path.read_text(encoding="utf-8", errors="replace")

    for line_no, line in enumerate(text.splitlines(), 1):
        for m in _PRIVATE_KEY_RE.finditer(line):
            findings.append(("PRIVATE_KEY", line_no, rel, m.group(0)))
        for m in _API_KEY_RE.finditer(line):
            findings.append(("API_KEY", line_no, rel, m.group(0)[:10] + "..."))
        for m in _AUTH_BEARER_RE.finditer(line):
            findings.append(("BEARER_TOKEN", line_no, rel, "Authorization: Bearer <redacted>"))
        for m in _PHONE_RE.finditer(line):
            findings.append(("CN_PHONE", line_no, rel, m.group(0)[:3] + "****" + m.group(0)[-4:]))
        for m in _EMAIL_RE.finditer(line):
            em = m.group(0)
            if not _is_placeholder_email(em):
                findings.append(("EMAIL", line_no, rel, em))
        for m in _TENANT_URL_RE.finditer(line):
            host = m.group(1).lower()
            if host in _PUBLIC_ALLOW_HOSTS:
                continue
            findings.append(("INTERNAL_TENANT_DOMAIN", line_no, rel, host))

    return findings


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="扫描敏感信息与内部租户域名（纯标准库，重建待Fan核）")
    parser.add_argument("target_dir", nargs="?", default=".", help="待扫描目录（默认当前目录）")
    args = parser.parse_args(argv)

    root = Path(args.target_dir).resolve()
    if not root.is_dir():
        print(f"[ERROR] 目录不存在: {root}", file=sys.stderr)
        return 2

    all_findings: List[Tuple[str, int, str, str]] = []
    scanned_files = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in _SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in _TEXT_EXTS and path.name not in {".gitignore", "LICENSE"}:
            continue
        scanned_files += 1
        all_findings.extend(scan_file(path, root))

    print(f"[secret_scan] root={root} files_scanned={scanned_files} findings={len(all_findings)}")
    for kind, line_no, rel, detail in all_findings:
        print(f"  ALERT [{kind}] {rel}:L{line_no} -> {detail}")

    return 1 if all_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
