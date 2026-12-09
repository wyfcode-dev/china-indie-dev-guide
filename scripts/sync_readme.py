#!/usr/bin/env python3
"""
Automatically syncs the latest published collections and guides from
https://dsw.wyfcode.com/llms.txt into README.md between AUTO-SYNC markers.
Zero third-party dependencies (Python 3 stdlib only).
"""

import re
import sys
import urllib.request
from datetime import datetime, timezone, timedelta

LLMS_URL = "https://dsw.wyfcode.com/llms.txt"
README_PATH = "README.md"

# Exclude non-tutorial casual/feedback threads from the curated technical guide list
EXCLUDE_CATEGORIES = ("灌水闲聊",)
EXCLUDE_TITLE_KEYWORDS = ("收集一下意见和建议", "白嫖Windows虚拟机")


def fetch_llms_txt(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "china-indie-dev-guide-sync/1.0 (+https://github.com/757065191/china-indie-dev-guide)"
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8")


def parse_section_items(md: str, heading: str):
    """Extract '- [Title](URL): Desc' entries under a specific '## heading'."""
    pattern = rf"^##\s+{re.escape(heading)}\s*\n(.*?)(?=^##\s+|\Z)"
    m = re.search(pattern, md, flags=re.MULTILINE | re.DOTALL)
    if not m:
        return []
    body = m.group(1)
    items = []
    for line in body.splitlines():
        line = line.strip()
        lm = re.match(r"^-\s+\[([^\]]+)\]\((https?://[^)]+)\):\s*(.*)$", line)
        if not lm:
            continue
        title, url, desc = lm.group(1).strip(), lm.group(2).strip(), lm.group(3).strip()
        items.append({"title": title, "url": url, "desc": desc})
    return items


def is_valid_guide(item: dict) -> bool:
    for cat in EXCLUDE_CATEGORIES:
        if f"[{cat}" in item["desc"]:
            return False
    for kw in EXCLUDE_TITLE_KEYWORDS:
        if kw in item["title"]:
            return False
    return True


def strip_meta_prefix(desc: str) -> str:
    # Remove leading '[技术分享 · 社区老王] ' or '[云主机] ' for cleaner list readability
    return re.sub(r"^\[[^\]]+\]\s*", "", desc).strip()


def replace_block(content: str, tag: str, new_body: str) -> str:
    start_marker = f"<!-- AUTO-SYNC:{tag}:START -->"
    end_marker = f"<!-- AUTO-SYNC:{tag}:END -->"
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        flags=re.DOTALL,
    )
    replacement = f"{start_marker}\n{new_body}\n{end_marker}"
    if not pattern.search(content):
        raise ValueError(f"Missing markers for {tag} in {README_PATH}")
    return pattern.sub(lambda _: replacement, content, count=1)


def main():
    llms_md = fetch_llms_txt(LLMS_URL)
    collections = parse_section_items(llms_md, "精选专题合集")
    raw_guides = parse_section_items(llms_md, "精选实战教程与经验")
    guides = [g for g in raw_guides if is_valid_guide(g)]

    if not collections or not guides:
        print(
            f"Aborting sync: parsed collections={len(collections)}, guides={len(guides)}",
            file=sys.stderr,
        )
        sys.exit(1)

    with open(README_PATH, "r", encoding="utf-8") as f:
        readme = f.read()

    # 1. Badges block (live collection + guide counts)
    badges_md = (
        "[![Live Portal](https://img.shields.io/badge/在线实战库-dsw.wyfcode.com-10b981?style=flat-square)](https://dsw.wyfcode.com/)\n"
        f"[![Collections](https://img.shields.io/badge/系统专题-{len(collections)}%20套完整路线-f59e0b?style=flat-square)](https://dsw.wyfcode.com/collections)\n"
        f"[![Guides](https://img.shields.io/badge/实战教程-{len(guides)}%20篇持续更新-6366f1?style=flat-square)](https://dsw.wyfcode.com/)\n"
        "[![Local DevTools](https://img.shields.io/badge/纯本地工具-12%20款免登录-38bdf8?style=flat-square)](https://dsw.wyfcode.com/tools)"
    )

    # 2. Collections table block
    col_lines = [
        "| 专题合集 | 内容说明 |",
        "| :--- | :--- |",
    ]
    for c in collections:
        desc = strip_meta_prefix(c["desc"])
        if len(desc) > 90:
            desc = desc[:90].rstrip("，。、 ") + "…"
        col_lines.append(f"| [**{c['title']}**]({c['url']}) | {desc} |")
    col_lines.append(
        "| [**12 款纯浏览器本地开发工具箱（免登录）**](https://dsw.wyfcode.com/tools) | JSON 格式化、时间戳、正则、二维码等，所有运算在浏览器本地完成，0 数据上传 |"
    )
    collections_md = "\n".join(col_lines)

    # 3. Latest guides list block (newest cards first by numeric card ID descending)
    def card_id_key(item):
        m = re.search(r"/cards/(\d+)", item["url"])
        return int(m.group(1)) if m else 0

    guides_sorted = sorted(guides, key=card_id_key, reverse=True)
    guide_lines = []
    for g in guides_sorted:
        desc = strip_meta_prefix(g["desc"])
        if len(desc) > 105:
            desc = desc[:105].rstrip("，。、 ") + "…"
        guide_lines.append(f"- [**{g['title']}**]({g['url']})  \n  {desc}")
    guides_md = "\n".join(guide_lines)

    updated = replace_block(readme, "BADGES", badges_md)
    updated = replace_block(updated, "COLLECTIONS", collections_md)
    updated = replace_block(updated, "GUIDES", guides_md)

    # Only update sync timestamp if actual content changed (prevents noisy daily empty commits!)
    def strip_ts(s: str) -> str:
        return re.sub(
            r"<!-- AUTO-SYNC:UPDATED:START -->.*?<!-- AUTO-SYNC:UPDATED:END -->",
            "",
            s,
            flags=re.DOTALL,
        )

    if strip_ts(updated) == strip_ts(readme):
        print(f"No content changes detected ({len(collections)} collections, {len(guides)} guides).")
        return

    bj_now = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M CST")
    updated = replace_block(
        updated,
        "UPDATED",
        f"> 🔄 本清单由 GitHub Actions 每日自动同步自 [`dsw.wyfcode.com/llms.txt`](https://dsw.wyfcode.com/llms.txt) · 最近同步：{bj_now}",
    )

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"README.md updated ({len(collections)} collections, {len(guides)} guides).")


if __name__ == "__main__":
    main()
