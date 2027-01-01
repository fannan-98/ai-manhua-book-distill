#!/usr/bin/env python3
"""重建待Fan核，非原文：本脚本未在本地 Vault / 豆包工作目录找到原稿，依据 SKILL.md 与 CHANGELOG.md 功能描述重建。

功能：
  1. 校验 Vault 下 Markdown 文件：书目必填小节、Frontmatter 与状态合法性、URL 格式、空占位、双链断链。
     解析双链前自动剥离 fenced code block、行内代码与 `<script>` / JSON 片段，消除网页脚本误报。
  2. 当提供 `--skill-dir`（或目录本身含 `SKILL.md`）时，校验 `SKILL.md` / `CHANGELOG.md` 中引用的
     `references/*.md`、`templates/*`、`scripts/*` 是否真实存在。

用法：
  python validate_vault.py [VAULT_ROOT] [--skill-dir SKILL_DIR]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple
from urllib.parse import urlparse

REQUIRED_BOOK_SECTIONS = [
    "元数据",
    "官方简介",
    "目录",
    "公开试读",
    "评价",
    "检索过程",
    "抓取状态",
    "版权备注",
]
ALLOWED_STATUSES = {
    "已抓取",
    "部分获取",
    "未找到",
    "需登录",
    "付费墙",
    "已失效",
    "历史丢失",
    "待获取",
    "待确认",
}

_FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
_FENCED_CODE_RE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)
_INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
_SCRIPT_TAG_RE = re.compile(r"<script\b[^>]*>.*?</script>", re.IGNORECASE | re.DOTALL)
_WIKILINK_RE = re.compile(r"\[\[([^\[\]|#\n]+)(?:#[^\[\]|]*)?(?:\|[^\[\]]*)?\]\]")
_URL_RE = re.compile(r"https?://[^\s<>()\"'`，。；：、]+")
_PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME)\b|待填写|待补充占位", re.IGNORECASE)
_SKILL_REF_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])((?:references|templates|scripts)/[A-Za-z0-9_.-]+\.(?:md|py|json|yaml|yml))"
)


def strip_non_prose(text: str) -> str:
    """剥离代码块、行内代码与 <script> 标签，避免将脚本/JSON 片段误识别为双链。"""
    cleaned = _SCRIPT_TAG_RE.sub("", text)
    cleaned = _FENCED_CODE_RE.sub("", cleaned)
    cleaned = _INLINE_CODE_RE.sub("", cleaned)
    return cleaned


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


def check_url_syntax(url: str) -> bool:
    url = url.rstrip(".,;:!?)>]}")
    if "<" in url or ">" in url:
        return False
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def validate_skill_refs(skill_dir: Path) -> Tuple[List[str], int]:
    errors: List[str] = []
    checked: Set[str] = set()
    for doc_name in ("SKILL.md", "CHANGELOG.md"):
        doc = skill_dir / doc_name
        if not doc.is_file():
            continue
        text = doc.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.splitlines(), 1):
            for match in _SKILL_REF_RE.finditer(line):
                rel = match.group(1)
                # 排除第三方仓库示例代码里引用的上游路径（例如 `skills/muse-video/scripts/...`）
                prefix = line[max(0, match.start() - 20) : match.start()]
                if prefix.endswith("muse-video/") or "production-contract.md" in rel:
                    continue
                if rel.endswith("*.py") or rel.endswith("*.md"):
                    continue
                checked.add(rel)
                target = skill_dir / rel
                if not target.exists():
                    errors.append(f"[REF_MISSING] {doc_name}:L{line_no} -> {rel} 不存在")
    return errors, len(checked)


def validate_vault(vault_root: Path, skill_dir: Path | None) -> Tuple[List[str], List[str], Dict[str, int]]:
    errors: List[str] = []
    warnings: List[str] = []
    skip_dirs = {".git", ".obsidian", "private", "__pycache__"}

    md_files = [
        p for p in sorted(vault_root.rglob("*.md")) if not any(part in skip_dirs for part in p.parts)
    ]
    known_stems: Set[str] = {p.stem for p in md_files}
    known_rel_no_ext: Set[str] = {
        p.relative_to(vault_root).with_suffix("").as_posix() for p in md_files
    }

    books_dir = vault_root / "01_书籍蒸馏"
    book_count = 0

    for md in md_files:
        rel = md.relative_to(vault_root).as_posix()
        text = md.read_text(encoding="utf-8", errors="replace")
        prose = strip_non_prose(text)
        meta = parse_frontmatter(text)

        # 书目必填小节与状态一致性检查
        if books_dir.exists() and books_dir in md.parents:
            book_count += 1
            if not meta:
                errors.append(f"[BOOK_NO_FRONTMATTER] {rel}: 缺少 YAML Frontmatter")
            else:
                status = meta.get("status", "")
                if status and status not in ALLOWED_STATUSES:
                    warnings.append(f"[BOOK_STATUS_UNKNOWN] {rel}: status='{status}'")
            for sec in REQUIRED_BOOK_SECTIONS:
                if not re.search(rf"^#+\s+.*{re.escape(sec)}", prose, re.MULTILINE):
                    errors.append(f"[BOOK_MISSING_SECTION] {rel}: 缺少小节 '{sec}'")

        # URL 语法检查（跳过代码/模板占位示例）
        for m in _URL_RE.finditer(prose):
            url = m.group(0)
            if not check_url_syntax(url):
                warnings.append(f"[URL_SUSPECT] {rel}: {url}")

        # 占位符提醒（跳过模板目录）
        if "templates/" not in rel:
            for hit in _PLACEHOLDER_RE.findall(prose):
                warnings.append(f"[PLACEHOLDER] {rel}: 命中占位词 '{hit}'")

        # 双链存在性检查（已剥离代码块/行内代码/<script>）
        if "templates/" not in rel and "references/04-obsidian-conventions.md" not in rel:
            for target_raw in _WIKILINK_RE.findall(prose):
                target = target_raw.strip()
                if not target or target in {"双链", "文件名", "相对路径/文件名"}:
                    continue
                if target not in known_stems and target not in known_rel_no_ext:
                    warnings.append(f"[BROKEN_WIKILINK] {rel}: [[{target}]] 未找到目标文件")

    ref_checked = 0
    if skill_dir is not None:
        ref_errors, ref_checked = validate_skill_refs(skill_dir)
        errors.extend(ref_errors)

    stats = {
        "md_files": len(md_files),
        "book_files": book_count,
        "skill_refs_checked": ref_checked,
        "errors": len(errors),
        "warnings": len(warnings),
    }
    return errors, warnings, stats


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验 Vault 结构、双链与 Skill 引用（纯标准库，重建待Fan核）")
    parser.add_argument("vault_root", nargs="?", default=".", help="Vault 根目录（默认当前目录）")
    parser.add_argument("--skill-dir", default=None, help="Skill 目录路径（用于校验 SKILL.md / CHANGELOG.md 引用）")
    args = parser.parse_args(argv)

    vault_root = Path(args.vault_root).resolve()
    if not vault_root.is_dir():
        print(f"[ERROR] 目录不存在: {vault_root}", file=sys.stderr)
        return 2

    skill_dir: Path | None = None
    if args.skill_dir:
        skill_dir = Path(args.skill_dir).resolve()
    elif (vault_root / "SKILL.md").is_file():
        skill_dir = vault_root
    elif (vault_root / "skills" / "ai-manhua-book-distill" / "SKILL.md").is_file():
        skill_dir = vault_root / "skills" / "ai-manhua-book-distill"

    errors, warnings, stats = validate_vault(vault_root, skill_dir)
    print(
        f"[validate_vault] md={stats['md_files']} books={stats['book_files']} "
        f"skill_refs_checked={stats['skill_refs_checked']} "
        f"errors={stats['errors']} warnings={stats['warnings']}"
    )
    for item in errors:
        print(f"  ERROR: {item}")
    for item in warnings:
        print(f"  WARN:  {item}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
