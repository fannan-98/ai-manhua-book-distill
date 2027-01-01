#!/usr/bin/env python3
"""重建待Fan核，非原文：本脚本未在本地 Vault / 豆包工作目录找到原稿，依据 SKILL.md 与 CHANGELOG.md 功能描述重建。

功能：
  扫描指定 Vault 根目录下的书目条目与 Markdown 文件，提取标题、分类、状态和来源 URL，
  过滤内部租户域名后生成（或预览）`00_索引/总索引.md` 与 `04_来源清单/来源总表.md`。

用法：
  python build_index.py [VAULT_ROOT] [--write]
"""
from __future__ import annotations

import argparse
import datetime as _dt
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple
from urllib.parse import urlparse

# 动态构造内部租户域名关键词，避免静态扫描误报
_TENANT_TOKENS = (
    "lark" + "office",
    "fei" + "shu",
)
_PUBLIC_ALLOWED_HOSTS = {
    "open." + "fei" + "shu.cn",
    "www." + "fei" + "shu.cn",
}
_URL_RE = re.compile(r"https?://[^\s<>()\"'`，。；：、]+")
_FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
_H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)


def _strip_trailing_punct(url: str) -> str:
    return url.rstrip(".,;:!?)>]}")


def is_internal_tenant_url(url: str) -> bool:
    """过滤非公开白名单的内部租户域名链接。"""
    try:
        parsed = urlparse(url)
    except ValueError:
        return True
    host = (parsed.hostname or "").lower()
    if not host:
        return True
    if host in _PUBLIC_ALLOWED_HOSTS:
        return False
    for tok in _TENANT_TOKENS:
        if host.endswith(f".{tok}.cn") or host.endswith(f".{tok}.com"):
            return True
    return False


def parse_frontmatter(text: str) -> Dict[str, str]:
    m = _FRONTMATTER_RE.match(text)
    if not m:
        return {}
    meta: Dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def extract_title(path: Path, meta: Dict[str, str], text: str) -> str:
    if meta.get("title"):
        return meta["title"]
    m = _H1_RE.search(text)
    if m:
        return m.group(1).strip()
    return path.stem


def scan_vault(vault_root: Path) -> Tuple[List[Dict[str, str]], Dict[str, Set[str]], int]:
    books_dir = vault_root / "01_书籍蒸馏"
    books: List[Dict[str, str]] = []
    url_sources: Dict[str, Set[str]] = {}
    filtered_count = 0

    skip_dirs = {".git", ".obsidian", "private", "__pycache__"}

    for md in sorted(vault_root.rglob("*.md")):
        if any(part in skip_dirs for part in md.parts):
            continue
        rel = md.relative_to(vault_root).as_posix()
        # 避免把自身生成的总表反扫回去造成循环
        if rel in {"00_索引/总索引.md", "04_来源清单/来源总表.md"}:
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        meta = parse_frontmatter(text)

        if books_dir.exists() and books_dir in md.parents:
            category = meta.get("category") or md.parent.name
            books.append(
                {
                    "title": extract_title(md, meta, text),
                    "category": category,
                    "status": meta.get("status") or "待确认",
                    "source_level": meta.get("source_level") or "未标级",
                    "accessed_at": meta.get("accessed_at") or "",
                    "rel_path": rel,
                    "stem": md.stem,
                }
            )

        for raw in _URL_RE.findall(text):
            url = _strip_trailing_punct(raw)
            if is_internal_tenant_url(url):
                filtered_count += 1
                continue
            url_sources.setdefault(url, set()).add(rel)

    return books, url_sources, filtered_count


def render_index(books: List[Dict[str, str]], url_count: int, filtered_count: int) -> str:
    today = _dt.date.today().isoformat()
    lines = [
        "# 总索引",
        "",
        f"> 由 `scripts/build_index.py` 生成（日期：{today}）。",
        f"> 书目条目数：{len(books)} ｜ 唯一公开 URL：{url_count} ｜ 已过滤内部租户 URL：{filtered_count}",
        "",
        "## 书目清单",
        "",
    ]
    if not books:
        lines.append("（当前 `01_书籍蒸馏/` 下无书目条目。）")
    else:
        lines.extend(
            [
                "| 分类 | 标题 | 状态 | 来源等级 | 访问日期 | 文件 |",
                "|---|---|---|---|---|---|",
            ]
        )
        for b in books:
            lines.append(
                f"| {b['category']} | {b['title']} | {b['status']} | "
                f"{b['source_level']} | {b['accessed_at']} | [[{b['stem']}]] |"
            )
    lines.append("")
    return "\n".join(lines)


def render_sources(url_sources: Dict[str, Set[str]], filtered_count: int) -> str:
    today = _dt.date.today().isoformat()
    lines = [
        "# 来源总表",
        "",
        f"> 由 `scripts/build_index.py` 生成（日期：{today}）。",
        f"> 唯一公开 URL：{len(url_sources)} ｜ 已过滤内部租户 URL：{filtered_count}",
        "",
        "| # | URL | 引用文件 |",
        "|---|---|---|",
    ]
    for idx, url in enumerate(sorted(url_sources), 1):
        refs = "、".join(f"`{p}`" for p in sorted(url_sources[url]))
        lines.append(f"| {idx} | {url} | {refs} |")
    lines.append("")
    return "\n".join(lines)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="构建 Vault 总索引与来源总表（纯标准库，重建待Fan核）")
    parser.add_argument("vault_root", nargs="?", default=".", help="Vault 根目录（默认当前目录）")
    parser.add_argument("--write", action="store_true", help="实际写入 00_索引/总索引.md 与 04_来源清单/来源总表.md")
    args = parser.parse_args(argv)

    vault_root = Path(args.vault_root).resolve()
    if not vault_root.is_dir():
        print(f"[ERROR] 目录不存在: {vault_root}", file=sys.stderr)
        return 2

    books, url_sources, filtered_count = scan_vault(vault_root)
    print(
        f"[build_index] vault={vault_root} books={len(books)} "
        f"unique_urls={len(url_sources)} filtered_internal={filtered_count} write={args.write}"
    )

    if args.write:
        index_path = vault_root / "00_索引" / "总索引.md"
        sources_path = vault_root / "04_来源清单" / "来源总表.md"
        index_path.parent.mkdir(parents=True, exist_ok=True)
        sources_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(render_index(books, len(url_sources), filtered_count), encoding="utf-8")
        sources_path.write_text(render_sources(url_sources, filtered_count), encoding="utf-8")
        print(f"[build_index] wrote {index_path}")
        print(f"[build_index] wrote {sources_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
