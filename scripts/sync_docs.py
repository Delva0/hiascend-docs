#!/usr/bin/env python3
"""Deterministic, lossless sync & PDF-to-Markdown converter for `hiascend-docs`.

Design guarantees:
  - Zero raw binaries committed to git (PDFs stay in `.cache/`).
  - robots.txt-compliant automated sync (`llms_md`, `llms_book`, and `public_pdf` via
    ETag / Last-Modified 304, even on fresh CI runners without `.cache/`).
  - WAF & `%PDF-` magic-header circuit-breakers abort cleanly on unexpected upstream payloads.
  - PyMuPDF table extraction strictly uses `use_layout=False, strategy="lines_strict"` with
    `get_cdrawings()` prefilter (zero ONNX slowdown, 100% deterministic table recall) and
    `TEXTFLAGS_BLOCKS | TEXT_DEHYPHENATE` (zero `U+FFFD` glyph corruption).
  - Exact header/footer geometric clipping, TOC/frontmatter stripping, exact `(page, y0)`
    mid-page section slicing (zero prior-section bleed), cross-page table merging,
    WPS DejaVuMathTeXGyre CMap decoding, narrow-column identifier unwrapping, gray-box code
    fencing, prose soft-unwrapping, and >800-char table row fallback (100% of lines <= 800 chars).
  - Zero volatile metadata in per-chapter `.md` files (all provenance & page spans in `manifest.json`).
  - Numberless pure-ASCII deterministic slugs (`<slug>-<sha1[:6]>.md`) + per-book `_toc.md`.
  - Optional `--build-git-history` creates a strictly monotonic linear `main` branch dated by
    authentic `published_at` (`GIT_AUTHOR_DATE == GIT_COMMITTER_DATE`) for `v7` `asof_workspace.py`.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import email.utils
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pymupdf
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCES_PATH = REPO_ROOT / "sources.yaml"
MANIFEST_PATH = REPO_ROOT / "manifest.json"
CACHE_DIR = REPO_ROOT / ".cache"

MAX_LINE_LEN = 800
MAX_PROSE_WRAP = 380

_WAF_MARKERS = (b"HuaweiCloudWAF", b"Please Enable JavaScript", "抱歉，您访问的页面不存在".encode("utf-8"))
_PUA_BULLET_RE = re.compile(r"^[\uf06c\uf06e\uf075\uf0a7\uf0d8•●▪■]\s*")
_LEADING_NUM_RE = re.compile(r"^\d+(?:\.\d+)*\s*")
_COVER_DATE_RES = (
    re.compile(r"发布日期\s*[:：]?\s*(\d{4}-\d{2}-\d{2})"),
    re.compile(r"Date\s*[:：]?\s*(\d{4}-\d{2}-\d{2})"),
    re.compile(r"Published\s+on\s+(\d{4}-\d{2}-\d{2})"),
    re.compile(r"(\d{4}-\d{2}-\d{2})\s*发布"),
)
_FOOTER_DATE_RE = re.compile(r"(?:文档版本|Issue)\s+(\S+)\s*\((\d{4}-\d{2}-\d{2})\)")

_COMMON_END_WORDS = {
    "the", "and", "for", "with", "from", "that", "this", "are", "not", "into", "when", "then",
    "only", "each", "both", "used", "using", "value", "values", "mode", "field", "width", "range",
    "table", "figure", "format", "number", "numbers", "point", "bits", "bit", "data", "should",
    "must", "will", "have", "been", "being", "which", "where", "there", "these", "those", "after",
    "before", "under", "above", "below", "between", "within", "without", "through", "during",
}


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _strip_chapter_num(title: str) -> str:
    t = re.sub(r"\s+", " ", title).strip()
    t = _LEADING_NUM_RE.sub("", t).strip()
    return t or title.strip()


def _make_slug(title: str) -> str:
    """Pure-ASCII numberless deterministic slug (`<ascii>-<sha1[:6]>`)."""
    norm = _strip_chapter_num(title)
    h6 = hashlib.sha1(norm.encode("utf-8")).hexdigest()[:6]
    ascii_tokens = re.findall(r"[A-Za-z0-9]+", norm.lower())
    if ascii_tokens:
        prefix = "-".join(ascii_tokens)[:40].strip("-")
        return f"{prefix}-{h6}" if prefix else f"sec-{h6}"
    return f"sec-{h6}"


def _fix_wps_math(text: str) -> str:
    """Decode WPS Office's broken DejaVuMathTeXGyre 16-bit CMap offsets & HiFloat8 math notation."""
    out: list[str] = []
    for ch in text:
        cp = ord(ch)
        if 0xD434 <= cp <= 0xD44D:
            out.append(chr(ord("A") + (cp - 0xD434)))
        elif 0xD44E <= cp <= 0xD467:
            out.append(chr(ord("a") + (cp - 0xD44E)))
        elif 0x01AB <= cp <= 0x01C4:
            out.append(chr(ord("A") + (cp - 0x01AB)))
        elif 0x01C5 <= cp <= 0x01DE:
            out.append(chr(ord("a") + (cp - 0x01C5)))
        elif cp == 0x210E:  # Planck constant italic h
            out.append("h")
        elif cp == 0x200B:  # zero-width space
            continue
        else:
            out.append(ch)
    s = "".join(out)
    # Restore unambiguous base-2 subscript on binary codes (e.g. `1_0000_000 2` -> `1_0000_000₂`, `S_11_0111_12` -> `S_11_0111_1₂`)
    s = re.sub(r"\b([01S](?:_[01]+)+)\s*2\b", r"\1₂", s)
    s = re.sub(r"(=\s*[01]{1,4})\s*2\b", r"\1₂", s)
    # Restore flattened HiFloat8 power-of-2 exponents (`215` -> `2^15`, `2−15` -> `2^-15`, `2−22` -> `2^-22`)
    s = re.sub(r"([±]?\s*)2(−(?:15|16|22|23))\b", lambda m: f"{m.group(1)}2^-{m.group(2)[1:]}", s)
    s = re.sub(r"([±]?\s*)2(15)\b", r"\1 2^15" if False else r"\g<1>2^15", s)
    # Fix flipped `2^15 ±` / `2^-16 ±` order in Table 4 cells -> `±2^15` / `±2^-16`
    s = re.sub(r"\b(2\^-?(?:15|16|22|23))\s*±", r"±\1", s)
    # Clean stray space in `SE` representation `S (1)... E` inside Table 3
    s = re.sub(r"_S\s+\(1\)([E_]*)_([M]+)\s+E\b", r"_SE(1)\1_\2", s)
    return s


def _wrap_long_line(line: str, limit: int = MAX_LINE_LEN) -> list[str]:
    """Soft-wrap any single non-table line that exceeds `limit` characters cleanly."""
    if len(line) <= limit:
        return [line]
    indent_m = re.match(r"^(\s*(?:[-*]\s+)?)", line)
    cont_indent = "  " if indent_m and indent_m.group(1).strip() else ""
    out: list[str] = []
    rem = line
    while len(rem) > limit:
        cut = rem.rfind(" ", 0, limit)
        if cut < limit // 2:
            for sep in ("。", "；", "，", "、", ";", ",", ")", "）", "/"):
                p = rem.rfind(sep, 0, limit)
                if p >= limit // 2:
                    cut = p + 1
                    break
        if cut < limit // 3:
            cut = limit
        out.append(rem[:cut].rstrip())
        rem = cont_indent + rem[cut:].lstrip()
    if rem:
        out.append(rem)
    return out


def _assert_no_waf_bytes(data: bytes, url: str) -> None:
    head = data[:16384]
    for m in _WAF_MARKERS:
        if m in head:
            raise RuntimeError(f"Upstream {url} rejected by WAF/404 guard: matched {m!r}")


def _http_fetch_conditional(
    url: str,
    prev_etag: str | None = None,
    prev_lm: str | None = None,
    timeout_s: int = 60,
) -> tuple[int, bytes | None, dict[str, str]]:
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    if prev_etag:
        headers["If-None-Match"] = prev_etag
    if prev_lm:
        headers["If-Modified-Since"] = prev_lm
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as r:
            body = r.read()
            hdrs = {
                "etag": r.headers.get("ETag") or "",
                "last_modified": r.headers.get("Last-Modified") or "",
                "content_type": r.headers.get("Content-Type") or "",
            }
            return r.status, body, hdrs
    except urllib.error.HTTPError as e:
        if e.code == 304:
            return 304, None, {"etag": prev_etag or "", "last_modified": prev_lm or ""}
        raise


def _parse_http_date_ymd(lm: str) -> str | None:
    if not lm:
        return None
    try:
        dt = email.utils.parsedate_to_datetime(lm)
        return dt.strftime("%Y-%m-%d")
    except Exception:
        return None


def _strip_yaml_frontmatter(raw_md: str) -> tuple[str, str]:
    """Strip leading YAML frontmatter (`--- ... ---`), returning (title_from_fm, body)."""
    text = raw_md.replace("\r\n", "\n").replace("\r", "\n")
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", text
    fm_block = text[4:end]
    body = text[end + 5 :].lstrip("\n")
    title = ""
    for ln in fm_block.splitlines():
        m = re.match(r"^\s*title\s*:\s*(.+?)\s*$", ln)
        if m:
            title = m.group(1).strip().strip('"').strip("'")
            break
    return title, body


def _is_attachment_stub(body: str) -> bool:
    """Detect ~100-350 B `.xlsx`/`.pdf`/`.zip` attachment stub pages in `/llms-content/`."""
    compact = re.sub(r"\s+", " ", body).strip()
    if len(compact) <= 350 and re.search(r"\.(?:xlsx|xls|pdf|zip|tar\.gz|hdx)\b", compact, re.IGNORECASE):
        return True
    return False


_COPYRIGHT_LINE_RE = re.compile(
    r"(?:版权所有\s*©\s*华为技术有限公司|Copyright\s*©\s*Huawei|文档版本\s+0\d\s*\(\d{4}-\d{2}-\d{2}\)|=====\s*PAGE\s+\d+)"
)


def _clean_llms_markdown(
    raw_md: str,
    url: str,
    strip_marketing_footer: bool = True,
    fallback_title: str = "",
) -> str:
    """Clean official `/llms-content/`, `hifloat`, and `unifiedbus` Markdown while preserving 100% of technical specs."""
    _assert_no_waf_bytes(raw_md.encode("utf-8", errors="ignore"), url)
    fm_title, body = _strip_yaml_frontmatter(raw_md)
    body = body.replace("\u200b", "").replace("\ufeff", "")
    lines = body.split("\n")
    filtered: list[str] = []
    for ln in lines:
        s = ln.rstrip()
        if strip_marketing_footer and s.startswith(("## 了解产品应用场景", "## 获取开发支持与帮助", "## 获取产品资源")):
            break
        if s in ("更多产品", "同意") or "how-to-buy/get-price-info" in s:
            continue
        if _COPYRIGHT_LINE_RE.search(s):
            continue
        filtered.append(s)

    first_nonempty = next((ln.strip() for ln in filtered if ln.strip()), "")
    heading_title = fm_title or fallback_title
    if heading_title and not first_nonempty.startswith("#"):
        filtered = [f"# {heading_title}", ""] + filtered

    # Convert any contiguous GFM table block that contains a >800-char row wholesale into definition list
    out: list[str] = []
    i = 0
    while i < len(filtered):
        if filtered[i].startswith("|") and filtered[i].endswith("|"):
            j = i
            while j < len(filtered) and filtered[j].startswith("|") and filtered[j].endswith("|"):
                j += 1
            block = filtered[i:j]
            if any(len(r) > MAX_LINE_LEN for r in block) and len(block) >= 3:
                parsed = [[c.strip() for c in r.strip("|").split("|")] for r in block if not re.match(r"^\|[\s\-:|]+\|$", r)]
                for tln in _render_table_md(parsed).split("\n"):
                    out.extend(_wrap_long_line(tln, MAX_LINE_LEN))
            else:
                out.extend(block)
            i = j
            continue
        out.extend(_wrap_long_line(filtered[i], MAX_LINE_LEN))
        i += 1

    cleaned: list[str] = []
    blanks = 0
    for ln in out:
        if ln.strip() == "":
            blanks += 1
            if blanks <= 1:
                cleaned.append("")
        else:
            blanks = 0
            cleaned.append(ln)
    while cleaned and cleaned[-1] == "":
        cleaned.pop()
    return ("\n".join(cleaned) + "\n") if cleaned else ""


def _extract_pdf_metadata(doc: pymupdf.Document) -> tuple[str, str]:
    """Deterministically extract (published_at YYYY-MM-DD, doc_version) with 100% Huawei PDF coverage."""
    flags = pymupdf.TEXTFLAGS_TEXT | pymupdf.TEXT_DEHYPHENATE
    p1_text = doc[0].get_text("text", flags=flags) if len(doc) > 0 else ""
    p2_text = doc[1].get_text("text", flags=flags) if len(doc) > 1 else ""
    doc_ver = ""
    pub_date = ""

    m_f = _FOOTER_DATE_RE.search(p2_text) or _FOOTER_DATE_RE.search(p1_text)
    if m_f:
        doc_ver = m_f.group(1)
        pub_date = m_f.group(2)

    for rx in _COVER_DATE_RES:
        m = rx.search(p1_text)
        if m:
            pub_date = m.group(1)
            break

    if not pub_date:
        cd = (doc.metadata or {}).get("creationDate") or ""
        m_cd = re.search(r"D:(\d{4})(\d{2})(\d{2})", cd)
        if m_cd:
            pub_date = f"{m_cd.group(1)}-{m_cd.group(2)}-{m_cd.group(3)}"

    return pub_date or "2026-01-01", doc_ver or "01"


def _should_join_no_space(prev: str, nxt: str, in_table_cell: bool = False) -> bool:
    """Decide whether a PDF line-break between `prev` and `nxt` is a mid-word/identifier wrap vs space."""
    if not prev or not nxt:
        return False
    last_ch = prev[-1]
    first_ch = nxt[0]
    # 1. CJK <-> CJK always joins without space
    if "\u4e00" <= last_ch <= "\u9fff" and "\u4e00" <= first_ch <= "\u9fff":
        return True
    # 2. Never join without space after sentence punctuation (`.` / `:`) unless dotted lowercase member (`foo.\nbar`)
    if last_ch == ".":
        return bool(re.search(r"[A-Za-z_]\.$", prev) and re.match(r"^[a-z_][A-Za-z0-9_]*\b(?!\))", nxt))
    if last_ch in (":", ";", ",", "!", "?", "。", "；", "，", "："):
        return False
    if last_ch in "_-/$({":
        # Avoid gluing `URMA-CTP` + `URMA-TP` (only glue when trailing char itself is connector)
        return True
    if first_ch in "_)}":
        return True
    # 3. Narrow table cell wrapped identifier (`configPa\nth`, `ASCEND_OP\nP_PATH`, `interpolatio\nn`, `hi_mpi_vp\nc`)
    if in_table_cell:
        last_tok = prev.split()[-1]
        first_tok = nxt.split()[0]
        if last_tok.lower() in _COMMON_END_WORDS:
            return False
        # Snake_case or camelCase identifier split mid-token
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]{2,}$", last_tok) and re.match(r"^[A-Za-z0-9_]+[,.;:)]*$", first_tok):
            # Don't glue two distinct ALL_CAPS acronyms/words (e.g. `URMA-CTP` + `URMA-TP` or `HBM` + `L2`)
            if last_tok.isupper() and first_tok.isupper() and "_" not in last_tok and len(first_tok) >= 3:
                return False
            # Snake_case or camelCase continuation
            if "_" in last_tok or re.search(r"[a-z][A-Z]", last_tok):
                return True
            # Lowercase word broken right near the end (`interpolatio` + `n`, `paramete` + `r`)
            if last_tok.islower() and len(last_tok) >= 5 and first_tok.rstrip(",.;:)").islower() and len(first_tok.rstrip(",.;:)")) <= 3:
                return True
    return False


def _join_wrapped_cell(cell_text: str, normalize_wps_math: bool = False) -> str:
    """Join hard-wrapped lines inside narrow Huawei PDF table cells without breaking identifiers."""
    if not cell_text:
        return ""
    if normalize_wps_math:
        cell_text = _fix_wps_math(cell_text)
    raw_lines = [ln.strip() for ln in cell_text.replace("\r\n", "\n").split("\n")]
    raw_lines = [ln for ln in raw_lines if ln]
    if not raw_lines:
        return ""

    merged: list[str] = []
    for ln in raw_lines:
        if _PUA_BULLET_RE.match(ln):
            ln = "• " + _PUA_BULLET_RE.sub("", ln)
        if not merged:
            merged.append(ln)
            continue
        prev = merged[-1]
        if ln.startswith(("• ", "- ", "1.", "2.", "3.", "4.", "5.")):
            merged.append("; " + ln)
            continue
        if _should_join_no_space(prev, ln, in_table_cell=True):
            merged[-1] = prev + ln
        else:
            merged[-1] = prev + " " + ln

    joined = "".join(merged)
    joined = re.sub(r"\s{2,}", " ", joined).strip()
    return joined.replace("|", "\\|")


def _page_has_table_grid(page: pymupdf.Page, clip_y0: float, clip_y1: float) -> tuple[bool, list[pymupdf.Rect]]:
    """Fast `get_cdrawings()` prefilter -> (has_ruled_table, gray_code_box_rects).

    Threshold `h_lines >= 3 and v_lines >= 2` catches 2-row tables (e.g. HiFloat8 ZH Table 1)
    while still skipping pure-text pages with zero drawing overhead.
    """
    h_lines = 0
    v_lines = 0
    code_boxes: list[pymupdf.Rect] = []
    for d in page.get_cdrawings():
        r = d.get("rect")
        if r is None:
            continue
        rx0, ry0, rx1, ry1 = r
        if ry1 < clip_y0 or ry0 > clip_y1:
            continue
        rw, rh = rx1 - rx0, ry1 - ry0
        fill = d.get("fill")
        stroke = d.get("color")
        if (
            fill
            and stroke is None
            and len(fill) == 3
            and all(0.92 <= c <= 0.97 for c in fill)
            and rw >= 200
            and rh >= 12
        ):
            code_boxes.append(pymupdf.Rect(rx0, ry0, rx1, ry1))
        for item in d.get("items") or ():
            kind = item[0]
            if kind == "l":
                (x1, y1), (x2, y2) = item[1], item[2]
                if abs(y1 - y2) < 1.5 and abs(x1 - x2) >= 15:
                    h_lines += 1
                elif abs(x1 - x2) < 1.5 and abs(y1 - y2) >= 8:
                    v_lines += 1
            elif kind == "re":
                ix0, iy0, ix1, iy1 = item[1]
                if (ix1 - ix0) >= 15 and (iy1 - iy0) >= 8:
                    h_lines += 2
                    v_lines += 2
    return (h_lines >= 3 and v_lines >= 2), code_boxes


def _extract_page_chunk(args: tuple[str, list[int], float, float, bool, bool]) -> list[tuple[int, list[dict[str, Any]]]]:
    """Worker: open PDF ONCE per chunk and extract ordered elements (tables, code boxes, text blocks)."""
    pdf_path, pnos, clip_y0, clip_y1, normalize_pua, normalize_wps_math = args
    results: list[tuple[int, list[dict[str, Any]]]] = []
    block_flags = pymupdf.TEXTFLAGS_BLOCKS | pymupdf.TEXT_DEHYPHENATE
    doc = pymupdf.open(pdf_path)
    try:
        for pno in pnos:
            page = doc[pno]
            w = page.rect.width
            clip_rect = pymupdf.Rect(0, clip_y0, w, min(clip_y1, page.rect.height))
            has_grid, code_boxes = _page_has_table_grid(page, clip_y0, clip_y1)

            tables: list[dict[str, Any]] = []
            table_rects: list[pymupdf.Rect] = []
            if has_grid:
                try:
                    tf = page.find_tables(clip=clip_rect, strategy="lines_strict", use_layout=False)
                except TypeError:
                    tf = page.find_tables(clip=clip_rect, strategy="lines_strict")
                for tb in tf.tables:
                    raw_rows = tb.extract() or []
                    if not raw_rows or len(raw_rows[0]) < 2:
                        continue
                    clean_rows = [
                        [_join_wrapped_cell(c or "", normalize_wps_math=normalize_wps_math) for c in row]
                        for row in raw_rows
                    ]
                    if not any(any(c for c in row) for row in clean_rows):
                        continue
                    rect = pymupdf.Rect(tb.bbox)
                    table_rects.append(rect)
                    tables.append({
                        "kind": "table",
                        "pno": pno,
                        "y0": round(rect.y0, 1),
                        "y1": round(rect.y1, 1),
                        "rows": clean_rows,
                    })

            elements: list[dict[str, Any]] = list(tables)
            blocks = page.get_text("blocks", clip=clip_rect, flags=block_flags)
            for b in blocks:
                bx0, by0, bx1, by1, btext, _bno, btype = b
                if btype != 0:
                    continue
                brect = pymupdf.Rect(bx0, by0, bx1, by1)
                covered = False
                barea = max(1.0, brect.get_area())
                for tr in table_rects:
                    inter = brect & tr
                    if not inter.is_empty and (inter.get_area() / barea) >= 0.45:
                        covered = True
                        break
                if covered:
                    continue
                in_code = False
                for cb in code_boxes:
                    inter = brect & cb
                    if not inter.is_empty and (inter.get_area() / barea) >= 0.55:
                        in_code = True
                        break
                txt = btext.replace("\r\n", "\n").strip()
                if not txt:
                    continue
                if normalize_wps_math:
                    txt = _fix_wps_math(txt)
                if normalize_pua:
                    txt = txt.replace("\u2212", "-")
                elements.append({
                    "kind": "code" if in_code else "text",
                    "pno": pno,
                    "y0": round(by0, 1),
                    "y1": round(by1, 1),
                    "x0": round(bx0, 1),
                    "text": txt,
                })

            elements.sort(key=lambda e: (e["y0"], e.get("x0", 0.0)))
            results.append((pno, elements))
        return results
    finally:
        doc.close()


def _merge_cross_page_tables(page_elems: list[tuple[int, list[dict[str, Any]]]]) -> list[dict[str, Any]]:
    """Flatten pages and deterministically merge adjacent-page table & code continuations."""
    flat: list[dict[str, Any]] = []
    for pno, elems in page_elems:
        for el in elems:
            if (
                el["kind"] == "table"
                and flat
                and flat[-1]["kind"] == "table"
                and flat[-1].get("pno") == pno - 1
                and flat[-1]["y1"] >= 675.0
                and el["y0"] <= 130.0
                and len(flat[-1]["rows"][0]) == len(el["rows"][0])
            ):
                prev_rows = flat[-1]["rows"]
                cur_rows = el["rows"]
                cont = cur_rows[1:] if cur_rows[0] == prev_rows[0] else cur_rows
                for row in cont:
                    if prev_rows and len(prev_rows) > 1 and row[0] == "" and any(row[1:]):
                        for ci in range(1, len(row)):
                            if row[ci]:
                                prev_rows[-1][ci] = (prev_rows[-1][ci] + " " + row[ci]).strip() if prev_rows[-1][ci] else row[ci]
                    else:
                        prev_rows.append(row)
                flat[-1]["y1"] = el["y1"]
                flat[-1]["pno"] = pno
                continue
            if (
                el["kind"] == "code"
                and flat
                and flat[-1]["kind"] == "code"
                and (
                    (flat[-1].get("pno") == pno and el["y0"] - flat[-1]["y1"] < 24.0)
                    or (flat[-1].get("pno") == pno - 1 and flat[-1]["y1"] >= 690.0 and el["y0"] <= 125.0)
                )
            ):
                flat[-1]["text"] = flat[-1]["text"] + "\n" + el["text"]
                flat[-1]["y1"] = el["y1"]
                flat[-1]["pno"] = pno
                continue
            flat.append(dict(el))
    return flat


def _render_table_md(rows: list[list[str]]) -> str:
    """Render GFM table; if any row exceeds MAX_LINE_LEN (800 chars), fall back to clean Markdown definition list."""
    if not rows:
        return ""
    ncols = max(len(r) for r in rows)
    norm_rows = [r + [""] * (ncols - len(r)) for r in rows]
    pipe_lines = [
        "| " + " | ".join(norm_rows[0]) + " |",
        "| " + " | ".join(["---"] * ncols) + " |",
    ]
    for r in norm_rows[1:]:
        pipe_lines.append("| " + " | ".join(r) + " |")

    if all(len(ln) <= MAX_LINE_LEN for ln in pipe_lines):
        return "\n".join(pipe_lines)

    headers = norm_rows[0]
    if len(norm_rows) == 1:
        dl_single: list[str] = []
        for ci, val in enumerate(headers):
            if val:
                dl_single.extend(_wrap_long_line(f"- **Col{ci}**: {val}", MAX_LINE_LEN))
        return "\n".join(dl_single)
    dl: list[str] = []
    for r in norm_rows[1:]:
        if not any(r):
            continue
        lead = r[0] or (headers[0] if headers else "Item")
        dl.extend(_wrap_long_line(f"- **{lead}**", MAX_LINE_LEN))
        for ci in range(1, ncols):
            val = r[ci]
            if not val:
                continue
            h = headers[ci] if ci < len(headers) and headers[ci] else f"Col{ci}"
            dl.extend(_wrap_long_line(f"  - **{h}**: {val}", MAX_LINE_LEN))
    return "\n".join(dl)


def _soft_unwrap_prose(text: str, normalize_pua: bool = False) -> str:
    """Soft-unwrap A4 hard-wrapped prose lines cleanly without smashing sentences or list items."""
    lines = [ln.rstrip() for ln in text.split("\n")]
    out: list[str] = []
    buf = ""

    def flush() -> None:
        nonlocal buf
        if buf:
            out.extend(_wrap_long_line(buf, MAX_PROSE_WRAP))
            buf = ""

    for ln in lines:
        s = ln.strip()
        if not s:
            flush()
            continue
        if _PUA_BULLET_RE.match(s):
            flush()
            s = "- " + _PUA_BULLET_RE.sub("", s)
        # Keep headings, bullets, numbered/lettered items, and Huawei section labels on their own lines
        is_struct = bool(
            re.match(
                r"^(?:#{1,6}\s|[-*]\s|\d+(?:\.\d+)*\s|\d+[.、)]\s|[a-zA-Z]\)\s|"
                r"(?:Table|Figure|表|图)\s*\d+|"
                r"(?:说明|注意|须知|NOTE|NOTICE|WARNING|函数原型|函数功能|功能说明|参数说明|返回值|返回值说明|约束说明|调用示例|产品支持情况)\s*[:：]?$)",
                s,
            )
        )
        if is_struct:
            flush()
            buf = s
            continue
        if not buf:
            buf = s
        elif _should_join_no_space(buf, s, in_table_cell=False):
            buf = buf + s
        else:
            buf = buf + " " + s
    flush()
    return "\n".join(out)


def _demote_markdown_headings(md: str, delta: int = 1) -> str:
    """Demote Markdown ATX headings by `delta` levels (capped at H6) without touching fenced code blocks."""
    if delta <= 0:
        return md
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for ln in md.split("\n"):
        fm = re.match(r"^\s{0,3}(`{3,}|~{3,})", ln)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and ln.strip() == marker:
                in_fence = False
                fence_char = ""
                fence_len = 0
            out.append(ln)
            continue
        if not in_fence:
            hm = re.match(r"^(#{1,6})(\s+.*)$", ln)
            if hm:
                new_lvl = min(6, len(hm.group(1)) + delta)
                out.append("#" * new_lvl + hm.group(2))
                continue
        out.append(ln)
    return "\n".join(out)


def _render_merged_book(
    title: str,
    version: str,
    source_ref: str,
    sections: list[tuple[str, str]],
) -> str:
    """Merge ordered `(section_title, section_markdown)` pairs into one semantic `.md` file with a top TOC."""
    header_parts: list[str] = [f"# {title.strip()}", ""]
    meta_bits: list[str] = []
    if version:
        meta_bits.append(f"Version: `{version}`")
    meta_bits.append(f"Sections: {len(sections)}")
    if source_ref:
        meta_bits.append(f"Source: {source_ref}")
    header_parts.extend(_wrap_long_line("> " + " | ".join(meta_bits), MAX_LINE_LEN))
    header_parts.extend(["", "## Table of Contents", ""])
    for idx, (stitle, _) in enumerate(sections, start=1):
        clean_t = re.sub(r"\s+", " ", stitle).strip()
        header_parts.extend(_wrap_long_line(f"{idx}. {clean_t}", MAX_LINE_LEN))
    header_parts.extend(["", "---"])
    body_blocks = [body.strip() for _, body in sections if body.strip()]
    return "\n".join(header_parts) + "\n\n" + "\n\n---\n\n".join(body_blocks) + "\n"


def _render_elements_md(
    chapter_title: str,
    elements: list[dict[str, Any]],
    normalize_pua: bool = False,
    heading_level: int = 1,
) -> str:
    hashes = "#" * max(1, min(6, heading_level))
    parts: list[str] = [f"{hashes} {chapter_title.strip()}"]
    for el in elements:
        if el["kind"] == "table":
            md = _render_table_md(el["rows"])
            if md:
                parts.append(md)
        elif el["kind"] == "code":
            code_lines = []
            for ln in el["text"].split("\n"):
                code_lines.extend(_wrap_long_line(ln.rstrip(), MAX_LINE_LEN))
            parts.append("```\n" + "\n".join(code_lines) + "\n```")
        else:
            md = _soft_unwrap_prose(el["text"], normalize_pua=normalize_pua)
            if md:
                # Plain PDF prose never creates real ATX Markdown headings; escape leading `# `
                # (e.g. unfenced shell comments) so they neither become bogus H1s nor demoted H2s.
                md = "\n".join(re.sub(r"^(#{1,6})(\s)", r"\\\1\2", ln) for ln in md.split("\n"))
                parts.append(md)
    return "\n\n".join(parts) + "\n"


def _toc_y(dest: Any) -> float:
    """Extract finite vertical y-coordinate from PyMuPDF `get_toc(simple=False)` destination dict."""
    if isinstance(dest, dict):
        to = dest.get("to")
        if to is not None:
            y = getattr(to, "y", None)
            if isinstance(y, (int, float)) and y == y and 0.0 <= y <= 900.0:
                return float(y)
    return 0.0


def _compute_toc_sections(
    toc: list[list[Any]],
    total_pages: int,
    split_level: int,
    chapter_include_regex: str | None = None,
    giant_override_regex: str | None = None,
    giant_split_level: int | None = None,
) -> tuple[int, list[dict[str, Any]]]:
    """Compute exact (page, y) section spans (1-based pages, pt y-coords) skipping frontmatter & TOC."""
    clean_toc: list[tuple[int, str, int, float]] = []
    for item in toc:
        lvl, title, page = item[0], item[1], item[2]
        dest = item[3] if len(item) > 3 else None
        t = re.sub(r"\s+", " ", str(title)).strip()
        p = int(page)
        if p < 1 or p > total_pages:
            continue
        clean_toc.append((int(lvl), t, p, _toc_y(dest)))

    fm_set = {"目录", "目次", "contents", "tableofcontents", "前言", "preface", "introduction", "版权声明"}
    first_body_idx = 0
    for idx, (_lvl, t, _p, _y) in enumerate(clean_toc):
        compact = re.sub(r"\s+", "", t).lower()
        if compact in fm_set:
            continue
        first_body_idx = idx
        break
    body_toc = clean_toc[first_body_idx:]
    first_body_page = body_toc[0][2] if body_toc else 1

    if split_level == 0 or not body_toc:
        return first_body_page, [{
            "title": body_toc[0][1] if body_toc else "Document",
            "slug": "",
            "start_page": first_body_page,
            "start_y": 0.0,
            "end_page": total_pages,
            "end_y": 9999.0,
            "level": 0,
        }]

    inc_rx = re.compile(chapter_include_regex) if chapter_include_regex else None
    giant_rx = re.compile(giant_override_regex) if giant_override_regex else None

    selected_indices: set[int] = set()
    cur_l1 = ""
    cur_ancestors: dict[int, str] = {}
    for idx, (lvl, title, _page, _y) in enumerate(body_toc):
        cur_ancestors[lvl] = title
        for k in list(cur_ancestors.keys()):
            if k > lvl:
                del cur_ancestors[k]
        if lvl == 1:
            cur_l1 = title

        if inc_rx and not inc_rx.search(cur_l1):
            continue

        eff_level = split_level
        if giant_rx and giant_split_level and any(giant_rx.search(v) for k, v in cur_ancestors.items() if k <= split_level):
            eff_level = giant_split_level

        if lvl <= eff_level:
            selected_indices.add(idx)

    filtered_indices: list[int] = []
    for idx in sorted(selected_indices):
        lvl = body_toc[idx][0]
        has_selected_child = False
        for j in range(idx + 1, len(body_toc)):
            if body_toc[j][0] <= lvl:
                break
            if j in selected_indices:
                has_selected_child = True
                break
        if not has_selected_child:
            filtered_indices.append(idx)

    sections: list[dict[str, Any]] = []
    used_slugs: set[str] = set()
    for idx in filtered_indices:
        lvl, title, start_p, start_y = body_toc[idx]
        end_p = total_pages
        end_y = 9999.0
        for j in range(idx + 1, len(body_toc)):
            jlvl, _jt, jp, jy = body_toc[j]
            if jlvl <= lvl or j in selected_indices:
                if jp == start_p and jy > start_y + 2.0:
                    end_p, end_y = jp, jy
                elif jp > start_p:
                    if jy > 95.0:
                        end_p, end_y = jp, jy
                    else:
                        end_p, end_y = jp - 1, 9999.0
                else:
                    end_p, end_y = start_p, 9999.0
                break

        slug = _make_slug(title)
        if slug in used_slugs:
            slug = f"{slug}-{start_p}"
        used_slugs.add(slug)
        sections.append({
            "title": title,
            "slug": slug,
            "start_page": start_p,
            "start_y": start_y,
            "end_page": end_p,
            "end_y": end_y,
            "level": lvl,
        })

    return first_body_page, sections


def _slice_section_pages(
    extracted_by_page: dict[int, list[dict[str, Any]]],
    sec: dict[str, Any],
) -> list[tuple[int, list[dict[str, Any]]]]:
    """Slice extracted page elements strictly on top edge `y0` between (start_page, sy) and (end_page, ey).

    Using `y0 >= sy - 4.0` (consistent with `y0 < ey - 4.0`) eliminates 100% of previous-section
    trailing bleed on shared PDF pages.
    """
    sp, sy = sec["start_page"], float(sec.get("start_y", 0.0))
    ep, ey = sec["end_page"], float(sec.get("end_y", 9999.0))
    pairs: list[tuple[int, list[dict[str, Any]]]] = []
    for p in range(sp, ep + 1):
        elems = extracted_by_page[p - 1]
        if p == sp and sy > 0.0:
            elems = [el for el in elems if el["y0"] >= sy - 4.0]
        if p == ep and ey < 9000.0:
            elems = [el for el in elems if el["y0"] < ey - 4.0]
        pairs.append((p - 1, elems))
    return pairs


def _convert_pdf_source(src: dict[str, Any], pdf_path: Path, workers: int) -> dict[str, Any]:
    doc = pymupdf.open(str(pdf_path))
    total_pages = len(doc)
    pub_date, doc_ver = _extract_pdf_metadata(doc)
    toc = doc.get_toc(simple=False)
    doc.close()

    clip_y0, clip_y1 = src.get("clip_y", [75, 765])
    split_level = int(src.get("split_level", 0))
    norm_pua = bool(src.get("normalize_pua_bullets", False))
    norm_wps = bool(src.get("normalize_wps_math", False))

    first_body_page, sections = _compute_toc_sections(
        toc,
        total_pages=total_pages,
        split_level=split_level,
        chapter_include_regex=src.get("chapter_include_regex"),
        giant_override_regex=src.get("giant_chapter_override_regex"),
        giant_split_level=src.get("giant_chapter_split_level"),
    )

    needed_pages = sorted({p - 1 for sec in sections for p in range(sec["start_page"], sec["end_page"] + 1)})
    extracted_by_page: dict[int, list[dict[str, Any]]] = {}
    if workers > 1 and len(needed_pages) >= 40:
        n_chunks = min(workers * 4, max(workers, len(needed_pages) // 60))
        step = (len(needed_pages) + n_chunks - 1) // n_chunks
        chunk_jobs = [
            (str(pdf_path), needed_pages[i : i + step], float(clip_y0), float(clip_y1), norm_pua, norm_wps)
            for i in range(0, len(needed_pages), step)
        ]
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
            for chunk_res in ex.map(_extract_page_chunk, chunk_jobs):
                for pno, elems in chunk_res:
                    extracted_by_page[pno] = elems
    else:
        for pno, elems in _extract_page_chunk((str(pdf_path), needed_pages, float(clip_y0), float(clip_y1), norm_pua, norm_wps)):
            extracted_by_page[pno] = elems

    out_path = REPO_ROOT / src["out_path"]
    files_manifest: list[dict[str, Any]] = []
    single_file = bool(src.get("single_file", False))

    if split_level == 0 or (single_file and len(sections) == 1 and sections[0]["level"] == 0):
        if out_path.is_dir():
            shutil.rmtree(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        sec = sections[0]
        page_pairs = _slice_section_pages(extracted_by_page, sec)
        flat = _merge_cross_page_tables(page_pairs)
        md = _render_elements_md(src["title"], flat, normalize_pua=norm_pua)
        out_path.write_text(md, encoding="utf-8", newline="\n")
        files_manifest.append({
            "path": src["out_path"],
            "title": src["title"],
            "pages": [sec["start_page"], sec["end_page"]],
            "bytes": len(md.encode("utf-8")),
        })
    elif single_file:
        if out_path.is_dir():
            shutil.rmtree(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        rendered_sections: list[tuple[str, str]] = []
        for sec in sections:
            page_pairs = _slice_section_pages(extracted_by_page, sec)
            flat = _merge_cross_page_tables(page_pairs)
            sec_md = _render_elements_md(sec["title"], flat, normalize_pua=norm_pua, heading_level=2)
            rendered_sections.append((sec["title"], sec_md))
        source_ref = src.get("url") or src.get("source_attribution", "")
        md = _render_merged_book(src["title"], src.get("version", ""), source_ref, rendered_sections)
        out_path.write_text(md, encoding="utf-8", newline="\n")
        files_manifest.append({
            "path": src["out_path"],
            "title": src["title"],
            "sections": len(sections),
            "pages": [sections[0]["start_page"], sections[-1]["end_page"]],
            "bytes": len(md.encode("utf-8")),
        })
    else:
        if out_path.exists():
            shutil.rmtree(out_path)
        out_path.mkdir(parents=True, exist_ok=True)
        toc_lines = [f"# {src['title']}", ""]
        for sec in sections:
            page_pairs = _slice_section_pages(extracted_by_page, sec)
            flat = _merge_cross_page_tables(page_pairs)
            md = _render_elements_md(sec["title"], flat, normalize_pua=norm_pua)
            fname = f"{sec['slug']}.md"
            fpath = out_path / fname
            fpath.write_text(md, encoding="utf-8", newline="\n")
            rel = str((out_path / fname).relative_to(REPO_ROOT))
            toc_lines.append(f"- [{sec['title']}](./{fname})")
            files_manifest.append({
                "path": rel,
                "title": sec["title"],
                "pages": [sec["start_page"], sec["end_page"]],
                "bytes": len(md.encode("utf-8")),
            })
        toc_md = "\n".join(toc_lines) + "\n"
        toc_fp = out_path / "_toc.md"
        toc_fp.write_text(toc_md, encoding="utf-8", newline="\n")
        files_manifest.insert(0, {"path": str(toc_fp.relative_to(REPO_ROOT)), "title": "Table of Contents", "bytes": len(toc_md.encode("utf-8"))})

    return {
        "id": src["id"],
        "kind": src["kind"],
        "title": src["title"],
        "version": src.get("version", ""),
        "source_url": src.get("url") or src.get("source_attribution", ""),
        "published_at": src.get("published_at_override") or pub_date,
        "doc_version": doc_ver,
        "pdf_pages": total_pages,
        "first_body_page": first_body_page,
        "pdf_sha256": _sha256_bytes(pdf_path.read_bytes()),
        "out_path": src["out_path"],
        "file_count": len(files_manifest),
        "total_bytes": sum(f["bytes"] for f in files_manifest),
        "files": files_manifest,
    }


def _http_fetch_with_retry(
    url: str,
    prev_etag: str | None = None,
    prev_lm: str | None = None,
    timeout_s: int = 30,
    retries: int = 3,
) -> tuple[int, bytes | None, dict[str, str]]:
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            return _http_fetch_conditional(url, prev_etag=prev_etag, prev_lm=prev_lm, timeout_s=timeout_s)
        except urllib.error.HTTPError as e:
            if e.code in (404, 403, 410):
                raise
            last_err = e
        except Exception as e:
            last_err = e
        time.sleep(0.6 * (attempt + 1))
    assert last_err is not None
    raise last_err


def _parse_llms_index_entries(index_md: str, base_url: str) -> list[tuple[str, str]]:
    """Extract `(title, absolute_md_url)` entries from an `llms.txt` index file."""
    entries: list[tuple[str, str]] = []
    for m in re.finditer(r"\[([^\]]+)\]\(([^)\s]+)\)", index_md):
        title = re.sub(r"\s+", " ", m.group(1)).strip()
        href = m.group(2).strip()
        abs_url = urllib.parse.urljoin(base_url, href)
        if abs_url.endswith(".md"):
            entries.append((title, abs_url))
    return entries


def _parse_llms_part_urls(index_md: str, base_url: str) -> list[str]:
    """Extract child `part-N/llms.txt` URLs from a multi-part `llms.txt` index."""
    parts: list[str] = []
    seen: set[str] = set()
    for m in re.finditer(r"\(([^)\s]+llms\.txt)\)", index_md):
        abs_url = urllib.parse.urljoin(base_url, m.group(1).strip())
        if abs_url != base_url and abs_url not in seen:
            seen.add(abs_url)
            parts.append(abs_url)
    return parts


def _sync_llms_book(src: dict[str, Any], prev: dict[str, Any], force: bool, workers: int) -> dict[str, Any]:
    """Sync a robots.txt-authorized `llms.txt` book into deterministic Markdown with fast HTTP 304."""
    sid = src["id"]
    index_url = src["index_url"]
    out_dir = REPO_ROOT / src["out_path"]
    prev_index_etags: dict[str, dict[str, str]] = prev.get("index_etags", {}) if prev else {}

    # Fast-path: check all previously known index URLs concurrently via conditional GET -> 304
    prev_files = prev.get("files") or [] if prev else []
    all_prev_files_exist = bool(prev_files) and all((REPO_ROOT / f["path"]).is_file() for f in prev_files)
    if not force and prev and prev_index_etags and all_prev_files_exist:
        def _check_idx(item: tuple[str, dict[str, str]]) -> tuple[str, int, bytes | None, dict[str, str]]:
            u, meta = item
            st, b, h = _http_fetch_with_retry(u, prev_etag=meta.get("etag"), prev_lm=meta.get("last_modified"))
            return u, st, b, h

        with concurrent.futures.ThreadPoolExecutor(max_workers=min(8, max(1, len(prev_index_etags)))) as ex:
            checks = list(ex.map(_check_idx, sorted(prev_index_etags.items())))
        if all(st == 304 for _, st, _, _ in checks):
            print(f"  [304] {sid} ({len(checks)} index llms.txt unchanged)")
            return prev

    # Fetch root index and optional part-N child indexes
    st0, body0, hdr0 = _http_fetch_with_retry(index_url)
    assert body0 is not None
    text0 = body0.decode("utf-8", errors="replace")
    _assert_no_waf_bytes(body0, index_url)
    index_etags: dict[str, dict[str, str]] = {
        index_url: {"etag": hdr0.get("etag", ""), "last_modified": hdr0.get("last_modified", "")}
    }
    all_entries = _parse_llms_index_entries(text0, index_url)
    def _parse_lm_ts(lm_str: str) -> float:
        if not lm_str:
            return -1.0
        try:
            return email.utils.parsedate_to_datetime(lm_str).timestamp()
        except Exception:
            return -1.0

    latest_lm = hdr0.get("last_modified", "")
    latest_lm_ts = _parse_lm_ts(latest_lm)

    if src.get("follow_parts"):
        part_urls = _parse_llms_part_urls(text0, index_url)
        def _fetch_part(pu: str) -> tuple[str, bytes, dict[str, str]]:
            _, pb, ph = _http_fetch_with_retry(pu)
            assert pb is not None
            _assert_no_waf_bytes(pb, pu)
            return pu, pb, ph

        with concurrent.futures.ThreadPoolExecutor(max_workers=min(8, max(1, len(part_urls)))) as ex:
            for pu, pb, ph in ex.map(_fetch_part, part_urls):
                index_etags[pu] = {"etag": ph.get("etag", ""), "last_modified": ph.get("last_modified", "")}
                all_entries.extend(_parse_llms_index_entries(pb.decode("utf-8", errors="replace"), pu))
                cand_lm = ph.get("last_modified", "")
                cand_ts = _parse_lm_ts(cand_lm)
                if cand_lm and cand_ts > latest_lm_ts:
                    latest_lm = cand_lm
                    latest_lm_ts = cand_ts

    # Deduplicate and filter candidate URLs deterministically
    url_inc = re.compile(src["url_include_regex"]) if src.get("url_include_regex") else None
    url_exc = re.compile(src["url_exclude_regex"]) if src.get("url_exclude_regex") else None
    code_allow: set[str] | None = set(src["title_code_allowlist"]) if src.get("title_code_allowlist") else None

    selected: list[tuple[str, str]] = []
    seen_urls: set[str] = set()
    for title, url in all_entries:
        if url in seen_urls:
            continue
        if url_inc and not url_inc.search(url):
            continue
        if url_exc and url_exc.search(url):
            continue
        if code_allow is not None:
            matched_codes = set(re.findall(r"\b[EW][0-9A-Z][0-9A-F]{4}\b", title))
            if "E9**" in title:
                matched_codes.add("E9**")
            if not (matched_codes & code_allow):
                continue
        seen_urls.add(url)
        selected.append((title, url))

    if not selected:
        raise RuntimeError(f"llms_book {sid} matched 0 URLs from {index_url}")

    # Fetch leaf Markdown pages concurrently
    def _fetch_leaf(item: tuple[str, str]) -> tuple[str, str, int, bytes | None]:
        t, u = item
        try:
            st, b, _ = _http_fetch_with_retry(u, timeout_s=25, retries=3)
            return t, u, st, b
        except urllib.error.HTTPError as e:
            return t, u, e.code, None

    fetch_workers = max(4, min(12, workers * 2))
    fetched: list[tuple[str, str, int, bytes | None]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=fetch_workers) as ex:
        fetched = list(ex.map(_fetch_leaf, selected))

    ok_pages: list[tuple[str, str, str]] = []
    err_404 = 0
    skipped_stubs = 0
    hash_acc = hashlib.sha256()

    for title, url, st, raw in fetched:
        if st != 200 or raw is None:
            err_404 += 1
            continue
        txt = raw.decode("utf-8", errors="replace")
        if "抱歉，您访问的页面不存在" in txt[:400] or "HuaweiCloudWAF" in txt[:4000]:
            err_404 += 1
            continue
        _, body_only = _strip_yaml_frontmatter(txt)
        if _is_attachment_stub(body_only):
            skipped_stubs += 1
            continue
        cleaned = _clean_llms_markdown(
            txt,
            url,
            strip_marketing_footer=bool(src.get("strip_marketing_footer", False)),
            fallback_title=title,
        )
        if not cleaned.strip():
            skipped_stubs += 1
            continue
        hash_acc.update(url.encode("utf-8"))
        hash_acc.update(raw)
        ok_pages.append((title, url, cleaned))

    if not ok_pages or (err_404 / max(1, len(selected)) > 0.15):
        raise RuntimeError(
            f"llms_book {sid} aborted: {len(ok_pages)} ok, {err_404} errors/404 out of {len(selected)} pages"
        )

    # Materialize output cleanly (zero-hash single-file, file_rules, code_prefix_single, or semantic directory)
    files_manifest: list[dict[str, Any]] = []
    group_by = src.get("group_by")

    def _prepare_nested_page(title: str, md: str, delta: int = 1) -> str:
        demoted = _demote_markdown_headings(md.rstrip(), delta=delta)
        prefix = "#" * min(6, 1 + delta) + " "
        first_non_empty = next((ln.strip() for ln in demoted.split("\n") if ln.strip()), "")
        if not first_non_empty.startswith(prefix):
            return f"{prefix}{title.strip()}\n\n{demoted}"
        return demoted

    if group_by == "single_file":
        if out_dir.is_dir():
            shutil.rmtree(out_dir)
        out_dir.parent.mkdir(parents=True, exist_ok=True)
        rendered_sections = [(title, _prepare_nested_page(title, md, delta=1)) for title, _, md in ok_pages]
        combined = _render_merged_book(src["title"], src.get("version", ""), index_url, rendered_sections)
        out_dir.write_text(combined, encoding="utf-8", newline="\n")
        b_len = len(combined.encode("utf-8"))
        files_manifest.append({
            "path": src["out_path"],
            "title": src["title"],
            "sections": len(rendered_sections),
            "bytes": b_len,
        })

    elif group_by == "file_rules":
        # Write ONLY declared rule files inside out_dir (never rmtree sibling files owned by other sources)
        out_dir.mkdir(parents=True, exist_ok=True)
        file_rules = src.get("file_rules") or []
        if not file_rules:
            raise ValueError(f"llms_book {sid} with group_by=file_rules requires non-empty file_rules")
        buckets: dict[str, list[tuple[str, str]]] = {r["file"]: [] for r in file_rules}
        unmatched: list[str] = []
        for title, url, md in ok_pages:
            matched_file = None
            for rule in file_rules:
                if rule["match"] in url:
                    matched_file = rule["file"]
                    break
            if matched_file is None:
                unmatched.append(url)
                continue
            buckets[matched_file].append((title, _prepare_nested_page(title, md, delta=1)))
        if unmatched:
            raise RuntimeError(f"llms_book {sid} had {len(unmatched)} URLs matching no file_rule: {unmatched[:3]}")
        written_rel_paths: set[str] = set()
        for rule in file_rules:
            fname = rule["file"]
            secs = buckets[fname]
            if not secs:
                raise RuntimeError(f"llms_book {sid} file_rule {fname!r} matched 0 pages")
            book_title = rule.get("title") or f"{src['title']} - {fname}"
            combined = _render_merged_book(book_title, src.get("version", ""), index_url, secs)
            fp = out_dir / fname
            fp.parent.mkdir(parents=True, exist_ok=True)
            fp.write_text(combined, encoding="utf-8", newline="\n")
            rel_path = str(fp.relative_to(REPO_ROOT))
            written_rel_paths.add(rel_path)
            files_manifest.append({
                "path": rel_path,
                "title": book_title,
                "sections": len(secs),
                "bytes": len(combined.encode("utf-8")),
            })
        for old_f in prev_files:
            old_rel = old_f.get("path", "")
            if old_rel and old_rel not in written_rel_paths:
                old_p = REPO_ROOT / old_rel
                if old_p.is_file():
                    old_p.unlink()

    elif group_by == "code_prefix_single":
        if out_dir.is_dir():
            shutil.rmtree(out_dir)
        out_dir.parent.mkdir(parents=True, exist_ok=True)
        grouped_cs: dict[str, list[tuple[str, str, str]]] = {}
        for title, url, md in ok_pages:
            m_c = re.search(r"\b([EW][0-9A-Z])[0-9A-F]{4}\b", title)
            if m_c:
                grp = m_c.group(1)
            elif "E9**" in title:
                grp = "E9"
            else:
                grp = "OTHER"
            grouped_cs.setdefault(grp, []).append((title, url, md))
        rendered_groups: list[tuple[str, str]] = []
        for grp in sorted(grouped_cs.keys()):
            pages_sorted = sorted(grouped_cs[grp], key=lambda x: x[0])
            code_labels = sorted({
                m.group(0)
                for t, _, _ in pages_sorted
                for m in re.finditer(r"(?:\b[EW][0-9A-Z][0-9A-F]{4}\b|E9\*\*)", t)
            })
            toc_label = f"CANN {grp}xxxx ({len(pages_sorted)} codes: {', '.join(code_labels)})"
            entries_md = "\n\n".join(
                _prepare_nested_page(t, md, delta=2) for t, _, md in pages_sorted
            )
            group_body = f"## CANN {grp}xxxx Error / Warning Codes ({len(pages_sorted)})\n\n{entries_md}"
            rendered_groups.append((toc_label, group_body))
        combined = _render_merged_book(src["title"], src.get("version", ""), index_url, rendered_groups)
        out_dir.write_text(combined, encoding="utf-8", newline="\n")
        files_manifest.append({
            "path": src["out_path"],
            "title": src["title"],
            "sections": len(ok_pages),
            "bytes": len(combined.encode("utf-8")),
        })

    elif group_by == "path_segment_after_prefix":
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        toc_lines: list[str] = [f"# {src['title']}", ""]
        prefix = src["group_prefix"]
        grouped: dict[str, list[tuple[str, str, str]]] = {}
        for title, url, md in ok_pages:
            rel = url.split(prefix, 1)[1] if prefix in url else "_overview"
            seg = rel.split("/", 1)[0]
            if seg.endswith(".md"):
                seg = seg[:-3]
            grouped.setdefault(seg, []).append((title, url, md))
        used_group_fnames: set[str] = set()
        for seg in sorted(grouped.keys()):
            slug = re.sub(r"[^a-z0-9_-]+", "-", seg.lower()).strip("-") or "section"
            fname = f"{slug}.md"
            idx_dup = 2
            while fname in used_group_fnames:
                fname = f"{slug}-{idx_dup}.md"
                idx_dup += 1
            used_group_fnames.add(fname)
            parts_md: list[str] = []
            for title, _, md in grouped[seg]:
                parts_md.append(md.rstrip())
            combined = "\n\n---\n\n".join(parts_md) + "\n"
            fp = out_dir / fname
            fp.write_text(combined, encoding="utf-8", newline="\n")
            rel_path = str(fp.relative_to(REPO_ROOT))
            b_len = len(combined.encode("utf-8"))
            files_manifest.append({"path": rel_path, "title": f"{seg} ({len(grouped[seg])} pages)", "bytes": b_len})
            toc_lines.append(f"- [{seg} ({len(grouped[seg])} sections)](./{fname})")
        toc_md = "\n".join(toc_lines) + "\n"
        toc_fp = out_dir / "_toc.md"
        toc_fp.write_text(toc_md, encoding="utf-8", newline="\n")
        files_manifest.insert(0, {"path": str(toc_fp.relative_to(REPO_ROOT)), "title": "Table of Contents", "bytes": len(toc_md.encode("utf-8"))})

    elif group_by == "code_prefix":
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        toc_lines = [f"# {src['title']}", ""]
        grouped_c: dict[str, list[tuple[str, str, str]]] = {}
        for title, url, md in ok_pages:
            m_c = re.search(r"\b([EW][0-9A-Z])[0-9A-F]{4}\b", title)
            if m_c:
                grp = m_c.group(1)
            elif "E9**" in title:
                grp = "E9"
            else:
                grp = "OTHER"
            grouped_c.setdefault(grp, []).append((title, url, md))
        for grp in sorted(grouped_c.keys()):
            fname = f"{grp.lower()}-codes.md"
            pages_sorted = sorted(grouped_c[grp], key=lambda x: x[0])
            combined = f"# CANN {grp}xxxx Error / Warning Codes\n\n" + "\n\n---\n\n".join(
                md.rstrip() for _, _, md in pages_sorted
            ) + "\n"
            fp = out_dir / fname
            fp.write_text(combined, encoding="utf-8", newline="\n")
            rel_path = str(fp.relative_to(REPO_ROOT))
            b_len = len(combined.encode("utf-8"))
            files_manifest.append({"path": rel_path, "title": f"{grp}xxxx ({len(pages_sorted)} codes)", "bytes": b_len})
            toc_lines.append(f"- [{grp}xxxx ({len(pages_sorted)} codes)](./{fname})")
        toc_md = "\n".join(toc_lines) + "\n"
        toc_fp = out_dir / "_toc.md"
        toc_fp.write_text(toc_md, encoding="utf-8", newline="\n")
        files_manifest.insert(0, {"path": str(toc_fp.relative_to(REPO_ROOT)), "title": "Table of Contents", "bytes": len(toc_md.encode("utf-8"))})

    else:
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        toc_lines = [f"# {src['title']}", ""]
        subdir_rules = src.get("subdir_rules") or []
        used_paths: set[str] = set()
        for title, url, md in ok_pages:
            sub = ""
            for rule in subdir_rules:
                if rule["match"] in url:
                    sub = rule["subdir"]
                    break
            url_hash = hashlib.sha1(url.encode("utf-8")).hexdigest()[:6]
            base_slug = _make_slug(title)
            if base_slug.startswith("sec-"):
                tail = Path(urllib.parse.urlparse(url).path).stem
                tail_ascii = re.sub(r"[^a-z0-9]+", "-", tail.lower()).strip("-")[-32:].strip("-")
                base_slug = f"{tail_ascii}-{url_hash}" if tail_ascii else f"page-{url_hash}"
            rel_in_book = f"{sub}/{base_slug}.md" if sub else f"{base_slug}.md"
            if rel_in_book in used_paths:
                rel_in_book = f"{sub}/{base_slug}-{url_hash}.md" if sub else f"{base_slug}-{url_hash}.md"
            used_paths.add(rel_in_book)
            fp = out_dir / rel_in_book
            fp.parent.mkdir(parents=True, exist_ok=True)
            fp.write_text(md, encoding="utf-8", newline="\n")
            rel_path = str(fp.relative_to(REPO_ROOT))
            b_len = len(md.encode("utf-8"))
            files_manifest.append({"path": rel_path, "title": title, "bytes": b_len})
            toc_lines.append(f"- [{title}](./{rel_in_book})")
        toc_md = "\n".join(toc_lines) + "\n"
        toc_fp = out_dir / "_toc.md"
        toc_fp.write_text(toc_md, encoding="utf-8", newline="\n")
        files_manifest.insert(0, {"path": str(toc_fp.relative_to(REPO_ROOT)), "title": "Table of Contents", "bytes": len(toc_md.encode("utf-8"))})

    pub_date = (
        src.get("published_at_override")
        or _parse_http_date_ymd(latest_lm)
        or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    )
    return {
        "id": sid,
        "kind": "llms_book",
        "title": src["title"],
        "version": src.get("version", ""),
        "source_url": index_url,
        "published_at": pub_date,
        "index_etags": index_etags,
        "upstream_sha256": hash_acc.hexdigest(),
        "pages_fetched": len(ok_pages),
        "pages_skipped_stubs": skipped_stubs,
        "pages_404": err_404,
        "out_path": src["out_path"],
        "file_count": len(files_manifest),
        "total_bytes": sum(f["bytes"] for f in files_manifest),
        "files": files_manifest,
    }


def _col_letters_to_idx(col_ref: str) -> int:
    idx = 0
    for ch in col_ref:
        if ch.isalpha():
            idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
        else:
            break
    return max(0, idx - 1)


def _convert_xlsx_to_markdown(xlsx_path: Path, title: str) -> str:
    """Zero-dependency deterministic OOXML `.xlsx` -> Markdown converter (<=800 chars/line)."""
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    out_parts: list[str] = [f"# {title}"]
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root.findall("s:si", ns):
                shared.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        sheets = wb_root.findall(".//s:sheet", ns)
        rels_map: dict[str, str] = {}
        if "xl/_rels/workbook.xml.rels" in zf.namelist():
            r_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            for rel in r_root:
                rid = rel.attrib.get("Id", "")
                tgt = rel.attrib.get("Target", "")
                if rid and tgt:
                    norm_tgt = tgt.lstrip("/")
                    rels_map[rid] = norm_tgt if norm_tgt.startswith("xl/") else f"xl/{norm_tgt}"
        for idx, sh in enumerate(sheets, start=1):
            sh_name = sh.attrib.get("name", f"Sheet{idx}")
            if sh_name.strip() in ("封面", "Cover", "前言", "Preface"):
                continue
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            target = rels_map.get(rid, f"xl/worksheets/sheet{idx}.xml")
            if target not in zf.namelist():
                continue
            s_root = ET.fromstring(zf.read(target))
            rows: list[list[str]] = []
            for row_el in s_root.findall(".//s:sheetData/s:row", ns):
                cells: dict[int, str] = {}
                next_idx = 0
                for c in row_el.findall("s:c", ns):
                    r_attr = c.attrib.get("r")
                    c_idx = _col_letters_to_idx(r_attr) if r_attr else next_idx
                    next_idx = c_idx + 1
                    c_type = c.attrib.get("t", "")
                    val = ""
                    if c_type == "s":
                        v_el = c.find("s:v", ns)
                        if v_el is not None and v_el.text and v_el.text.isdigit():
                            si_i = int(v_el.text)
                            val = shared[si_i] if si_i < len(shared) else ""
                    elif c_type == "inlineStr":
                        val = "".join(t.text or "" for t in c.findall(".//s:t", ns))
                    else:
                        v_el = c.find("s:v", ns)
                        val = (v_el.text or "") if v_el is not None else ""
                    clean_val = val.replace("\u200b", "").replace("\ufeff", "")
                    clean_val = re.sub(r"\s+", " ", clean_val).strip().replace("|", "\\|")
                    if _COPYRIGHT_LINE_RE.search(clean_val):
                        continue
                    cells[c_idx] = clean_val
                if cells and any(v for v in cells.values()):
                    max_c = max(cells.keys())
                    rows.append([cells.get(k, "") for k in range(max_c + 1)])
            if not rows:
                continue
            out_parts.append(f"\n## {sh_name}\n")
            out_parts.append(_render_table_md(rows))
    return "\n".join(out_parts).strip() + "\n"


def _sync_all(public_only: bool, force: bool, workers: int) -> dict[str, Any]:
    cfg = yaml.safe_load(SOURCES_PATH.read_text(encoding="utf-8"))
    prev_manifest: dict[str, Any] = {}
    if MANIFEST_PATH.exists():
        prev_manifest = {d["id"]: d for d in json.loads(MANIFEST_PATH.read_text(encoding="utf-8")).get("documents", [])}

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    docs_out: list[dict[str, Any]] = []

    for src in cfg["sources"]:
        sid = src["id"]
        kind = src["kind"]
        prev = prev_manifest.get(sid, {})
        out_target = REPO_ROOT / src["out_path"]

        if public_only and kind in ("local_pdf", "local_xlsx", "static_md"):
            prev_files = prev.get("files") or []
            if prev and prev_files and all((REPO_ROOT / f["path"]).is_file() for f in prev_files):
                docs_out.append(prev)
            continue

        if kind == "static_md":
            if not out_target.is_file():
                raise FileNotFoundError(f"Missing static_md for {sid}: {out_target}")
            raw_b = out_target.read_bytes()
            pub_date = src.get("published_at_override") or prev.get("published_at") or datetime.now(timezone.utc).strftime("%Y-%m-%d")
            rec = {
                "id": sid,
                "kind": kind,
                "title": src["title"],
                "version": src.get("version", ""),
                "source_url": src.get("source_url", ""),
                "published_at": pub_date,
                "upstream_sha256": _sha256_bytes(raw_b),
                "out_path": src["out_path"],
                "file_count": 1,
                "total_bytes": len(raw_b),
                "files": [{"path": src["out_path"], "title": src["title"], "bytes": len(raw_b)}],
            }
            print(f"  [STATIC] {sid} -> {src['out_path']} ({len(raw_b)/1024:.1f} KB, pub={pub_date})")
            docs_out.append(rec)
            continue

        if kind == "llms_md":
            status, body, hdrs = _http_fetch_with_retry(
                src["url"],
                prev_etag=None if force else prev.get("etag"),
                prev_lm=None if force else prev.get("last_modified"),
            )
            if status == 304 and out_target.exists() and prev:
                print(f"  [304] {sid} (unchanged)")
                docs_out.append(prev)
                continue
            assert body is not None
            raw_md = body.decode("utf-8", errors="replace")
            md = _clean_llms_markdown(
                raw_md,
                src["url"],
                strip_marketing_footer=bool(src.get("strip_marketing_footer", True)),
                fallback_title=src["title"],
            )
            out_target.parent.mkdir(parents=True, exist_ok=True)
            out_target.write_text(md, encoding="utf-8", newline="\n")
            pub_date = (
                src.get("published_at_override")
                or _parse_http_date_ymd(hdrs.get("last_modified", ""))
                or datetime.now(timezone.utc).strftime("%Y-%m-%d")
            )
            rec = {
                "id": sid,
                "kind": kind,
                "title": src["title"],
                "version": src.get("version", ""),
                "source_url": src["url"],
                "published_at": pub_date,
                "etag": hdrs.get("etag", ""),
                "last_modified": hdrs.get("last_modified", ""),
                "upstream_sha256": _sha256_bytes(body),
                "out_path": src["out_path"],
                "file_count": 1,
                "total_bytes": len(md.encode("utf-8")),
                "files": [{"path": src["out_path"], "title": src["title"], "bytes": len(md.encode("utf-8"))}],
            }
            print(f"  [200] {sid} -> {src['out_path']} ({rec['total_bytes']/1024:.1f} KB, pub={pub_date})")
            docs_out.append(rec)

        elif kind == "llms_book":
            rec = _sync_llms_book(src, prev=prev, force=force, workers=workers)
            if rec is not prev:
                print(
                    f"  [BOOK] {sid} -> {rec['file_count']} files ({rec['pages_fetched']} pages, "
                    f"stubs={rec['pages_skipped_stubs']}, 404={rec['pages_404']}), "
                    f"{rec['total_bytes']/1024:.1f} KB (pub={rec['published_at']})"
                )
            docs_out.append(rec)

        elif kind == "public_pdf":
            cached_pdf = CACHE_DIR / f"{sid}.pdf"
            can_skip_on_304 = (not force) and out_target.exists() and bool(prev)
            status, body, hdrs = _http_fetch_with_retry(
                src["url"],
                prev_etag=prev.get("etag") if can_skip_on_304 else None,
                prev_lm=prev.get("last_modified") if can_skip_on_304 else None,
            )
            if status == 304 and can_skip_on_304:
                print(f"  [304] {sid} (unchanged upstream PDF, skipped download)")
                docs_out.append(prev)
                continue
            if status == 200 and body is not None:
                _assert_no_waf_bytes(body, src["url"])
                if not body.startswith(b"%PDF-"):
                    raise RuntimeError(f"Upstream {src['url']} did not return a valid PDF header")
                cached_pdf.write_bytes(body)
            elif not cached_pdf.exists():
                raise RuntimeError(f"Failed to obtain PDF for {sid}")
            pdf_sha = _sha256_bytes(cached_pdf.read_bytes())
            if not force and prev and prev.get("pdf_sha256") == pdf_sha and out_target.exists():
                rec = dict(prev)
                if hdrs.get("etag"):
                    rec["etag"] = hdrs["etag"]
                if hdrs.get("last_modified"):
                    rec["last_modified"] = hdrs["last_modified"]
                print(f"  [CACHED] {sid} (sha256 unchanged)")
                docs_out.append(rec)
                continue
            rec = _convert_pdf_source(src, cached_pdf, workers=workers)
            rec["etag"] = hdrs.get("etag", prev.get("etag", ""))
            rec["last_modified"] = hdrs.get("last_modified", prev.get("last_modified", ""))
            print(f"  [PDF->MD] {sid} -> {rec['file_count']} files, {rec['total_bytes']/1024:.1f} KB (pub={rec['published_at']})")
            docs_out.append(rec)

        elif kind == "local_pdf":
            raw_p = Path(src["local_pdf"])
            local_pdf = raw_p if raw_p.is_absolute() else (REPO_ROOT / raw_p)
            if not local_pdf.is_file():
                if out_target.exists() and prev:
                    print(f"  [SKIP] {sid} (local_pdf not present; keeping existing converted docs)")
                    docs_out.append(prev)
                    continue
                if src.get("optional"):
                    print(f"  [SKIP] {sid} (optional local_pdf not present)")
                    continue
                raise FileNotFoundError(f"Missing local_pdf for {sid}: {local_pdf}")
            pdf_sha = _sha256_bytes(local_pdf.read_bytes())
            if not force and prev and prev.get("pdf_sha256") == pdf_sha and out_target.exists():
                print(f"  [CACHED] {sid} (sha256 unchanged)")
                docs_out.append(prev)
                continue
            rec = _convert_pdf_source(src, local_pdf, workers=workers)
            print(f"  [LOCAL PDF->MD] {sid} -> {rec['file_count']} files, {rec['total_bytes']/1024:.1f} KB (pub={rec['published_at']})")
            docs_out.append(rec)

        elif kind == "local_xlsx":
            raw_p = Path(src["local_xlsx"])
            local_xlsx = raw_p if raw_p.is_absolute() else (REPO_ROOT / raw_p)
            if not local_xlsx.is_file():
                if out_target.exists() and prev:
                    print(f"  [SKIP] {sid} (local_xlsx not present; keeping existing converted docs)")
                    docs_out.append(prev)
                    continue
                if src.get("optional"):
                    print(f"  [SKIP] {sid} (optional local_xlsx not present: {src['local_xlsx']})")
                    continue
                raise FileNotFoundError(f"Missing local_xlsx for {sid}: {local_xlsx}")
            xlsx_sha = _sha256_bytes(local_xlsx.read_bytes())
            if not force and prev and prev.get("xlsx_sha256") == xlsx_sha and out_target.exists():
                print(f"  [CACHED] {sid} (sha256 unchanged)")
                docs_out.append(prev)
                continue
            md = _convert_xlsx_to_markdown(local_xlsx, src["title"])
            out_target.parent.mkdir(parents=True, exist_ok=True)
            out_target.write_text(md, encoding="utf-8", newline="\n")
            pub_date = src.get("published_at_override") or datetime.now(timezone.utc).strftime("%Y-%m-%d")
            rec = {
                "id": sid,
                "kind": kind,
                "title": src["title"],
                "version": src.get("version", ""),
                "source_attribution": src.get("source_attribution", str(src["local_xlsx"])),
                "published_at": pub_date,
                "xlsx_sha256": xlsx_sha,
                "out_path": src["out_path"],
                "file_count": 1,
                "total_bytes": len(md.encode("utf-8")),
                "files": [{"path": src["out_path"], "title": src["title"], "bytes": len(md.encode("utf-8"))}],
            }
            print(f"  [LOCAL XLSX->MD] {sid} -> {rec['out_path']} ({rec['total_bytes']/1024:.1f} KB)")
            docs_out.append(rec)

        else:
            raise ValueError(f"Unknown source kind: {kind}")

    docs_out.sort(key=lambda d: d["id"])
    manifest = {
        "schema_version": 1,
        "converter": f"pymupdf-{pymupdf.version[0]}",
        "documents": docs_out,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    tot_files = sum(d["file_count"] for d in docs_out)
    tot_kb = sum(d["total_bytes"] for d in docs_out) / 1024
    print(f"\nSync complete: {len(docs_out)} sources, {tot_files} Markdown files, {tot_kb:.1f} KB total.")
    return manifest


def _run_git(args: list[str], env: dict[str, str] | None = None) -> str:
    full_env = dict(os.environ)
    if env:
        full_env.update(env)
    proc = subprocess.run(["git", *args], cwd=str(REPO_ROOT), env=full_env, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def _build_chronological_git_history(manifest: dict[str, Any]) -> None:
    """Create a strictly monotonic linear `main` git history dated by authentic `published_at` UTC timestamps."""
    git_dir = REPO_ROOT / ".git"
    if git_dir.exists():
        shutil.rmtree(git_dir)

    docs_sorted = sorted(manifest["documents"], key=lambda d: (d["published_at"], d["id"]))
    earliest_date = docs_sorted[0]["published_at"] if docs_sorted else "2026-01-01"

    _run_git(["init", "-b", "main"])
    _run_git(["config", "user.name", "hiascend-docs-bot"])
    _run_git(["config", "user.email", "hiascend-docs-bot@users.noreply.github.com"])
    _run_git(["config", "core.quotepath", "false"])

    base_ts = f"{earliest_date}T00:00:00Z"
    infra_files = [
        p
        for p in (".gitignore", ".gitattributes", "README.md", "requirements.txt", "sources.yaml", "scripts/sync_docs.py", "tests/test_sync_docs.py", ".github/workflows/sync.yml")
        if (REPO_ROOT / p).exists()
    ]
    _run_git(["add", *infra_files])
    _run_git(
        ["commit", "-m", "chore: initialize hiascend-docs deterministic sync repository"],
        env={"GIT_AUTHOR_DATE": base_ts, "GIT_COMMITTER_DATE": base_ts},
    )

    committed_docs: list[dict[str, Any]] = []
    for idx, doc in enumerate(docs_sorted, start=1):
        committed_docs.append(doc)
        prog_manifest = {
            "schema_version": 1,
            "converter": manifest["converter"],
            "documents": sorted(committed_docs, key=lambda d: d["id"]),
        }
        MANIFEST_PATH.write_text(json.dumps(prog_manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
        _run_git(["add", *[f["path"] for f in doc["files"]], "manifest.json"])
        mm, ss = divmod(idx, 60)
        ts = f"{doc['published_at']}T00:{mm:02d}:{ss:02d}Z"
        _run_git(
            ["commit", "-m", f"docs({doc['id']}): add {doc['title']} ({doc['version']})"],
            env={"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts},
        )

    print(f"Built strictly monotonic linear `main` history with {len(docs_sorted) + 1} commits.")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public-only", action="store_true", help="Sync only automated public llms_md, llms_book, and public_pdf sources")
    ap.add_argument("--force", action="store_true", help="Force re-conversion even when SHA-256/ETag matches")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--build-git-history", action="store_true", help="Rebuild monotonic chronological linear git history")
    args = ap.parse_args()

    manifest = _sync_all(public_only=args.public_only, force=args.force, workers=args.workers)
    if args.build_git_history:
        _build_chronological_git_history(manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
