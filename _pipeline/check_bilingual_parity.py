#!/usr/bin/env python3
"""Automated Gate 1 & Gate 2 Bilingual Parity Checker (BIL-001..003 & Locked Glossary).

Usage:
  python3 _pipeline/check_bilingual_parity.py --help
  python3 _pipeline/check_bilingual_parity.py --compute-hashes [ch01-sentential-logic ...]
  python3 _pipeline/check_bilingual_parity.py [ch01-sentential-logic ...]
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
EN_DIR = REPO_ROOT / "en"
FA_DIR = REPO_ROOT / "fa"
GLOSSARY_PATH = REPO_ROOT / "_pipeline" / "glossary-en-fa.yaml"

_FM_RE = re.compile(r"\A---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)")
_CODE_FENCE_RE = re.compile(r"```[\s\S]*?```|~~~[\s\S]*?~~~|`[^`\n]+`")
_MATH_BLOCK_RE = re.compile(r"\$\$[\s\S]*?\$\$|(?<!\\)\$[^\n$]+?(?<!\\)\$")
_PERSIAN_RE = re.compile(r"[\u0600-\u06FF]")
_ANCHOR_RE = re.compile(r"\{#([a-zA-Z0-9_-]+)\}")
_ATTR_IDS_RE = re.compile(r"\b(?:uses|proves)=[\"']([^\"']+)[\"']")
_WIKILINK_RE = re.compile(r"(!?)\[\[([^\]|#\n]+)(?:#([^\]|\n]+))?(?:\|[^\]\n]+)?\]\]")
_GGB_BLOCK_RE = re.compile(r"```geogebra[ \t]*\r?\n([\s\S]*?)\r?\n```")

LOCKED_FM_KEYS = (
    "uid",
    "kind",
    "subtype",
    "slug",
    "schema_version",
    "msc_primary",
    "msc_secondary",
    "tracks",
    "theory_scope",
    "level",
    "bloom_cognitive",
    "bloom_knowledge",
    "dok",
    "sources",
    "proof_methods",
    "is_constructive",
    "value_type",
    "foundational_context",
    "ce_role",
    "conv_nat",
    "conv_ring",
    "conv_compact",
    "conv_quasicompact",
    "conv_matrix_action",
    "conv_composition_order",
)


def split_note(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    m = _FM_RE.match(text)
    if not m:
        return {}, text
    fm = yaml.safe_load(m.group(1)) or {}
    body = text[m.end() :]
    return fm, body


def body_sha256_12(body: str) -> str:
    return "sha256:" + hashlib.sha256(body.encode("utf-8")).hexdigest()[:12]


def list_md_files(base: Path, scopes: list[str]) -> list[Path]:
    if not scopes:
        return sorted(p.relative_to(base) for p in base.rglob("*.md"))
    files: list[Path] = []
    for s in scopes:
        target = base / s
        if target.is_file():
            files.append(target.relative_to(base))
        elif target.is_dir():
            files.extend(sorted(p.relative_to(base) for p in target.rglob("*.md")))
    return sorted(set(files))


def extract_structural_tokens(body: str) -> dict[str, Any]:
    cleaned = _CODE_FENCE_RE.sub("", body)
    anchors = set(_ANCHOR_RE.findall(cleaned))
    uses_proves: list[tuple[str, ...]] = []
    for raw in _ATTR_IDS_RE.findall(cleaned):
        uses_proves.append(tuple(sorted(x.strip() for x in raw.split(",") if x.strip())))
    links: list[tuple[str, str, str]] = []
    for is_emb, tgt, anc in _WIKILINK_RE.findall(cleaned):
        links.append((is_emb, tgt.strip(), anc.strip()))
    ggb_sigs: list[tuple[str | None, int]] = []
    for raw_ggb in _GGB_BLOCK_RE.findall(body):
        try:
            g = yaml.safe_load(raw_ggb) or {}
            ggb_sigs.append((g.get("id"), len(g.get("commands") or [])))
        except yaml.YAMLError:
            ggb_sigs.append(("__parse_error__", -1))
    return {
        "anchors": anchors,
        "uses_proves": sorted(uses_proves),
        "links": sorted(links),
        "ggb": ggb_sigs,
    }


def check_math_bidi_purity(body: str) -> list[str]:
    without_code = _CODE_FENCE_RE.sub("", body)
    hits: list[str] = []
    for m in _MATH_BLOCK_RE.finditer(without_code):
        eq = m.group(0)
        if _PERSIAN_RE.search(eq):
            hits.append(eq[:80].replace("\n", " "))
    return hits


def load_forbidden_terms() -> list[tuple[str, str]]:
    if not GLOSSARY_PATH.is_file():
        return []
    data = yaml.safe_load(GLOSSARY_PATH.read_text(encoding="utf-8")) or {}
    terms: list[tuple[str, str]] = []
    for sec in data.get("sections", []):
        for entry in sec.get("entries", []):
            en_term = entry.get("en", "")
            for forb in entry.get("forbidden") or []:
                f = str(forb).strip()
                # Ignore descriptive hints containing "به جای" or "بدون"
                if f and "به جای" not in f and "بدون" not in f and "در متن" not in f:
                    terms.append((f, en_term))
    return terms


def check_parity(scopes: list[str]) -> int:
    en_rels = list_md_files(EN_DIR, scopes)
    if not en_rels:
        print(f"No markdown files found in {EN_DIR} for scopes={scopes}", file=sys.stderr)
        return 2

    forbidden = load_forbidden_terms()
    errors = 0
    warnings = 0

    for rel in en_rels:
        en_p = EN_DIR / rel
        fa_p = FA_DIR / rel
        if not fa_p.is_file():
            print(f"[ERROR] MISSING_FA: {rel}")
            errors += 1
            continue

        en_fm, en_body = split_note(en_p)
        fa_fm, fa_body = split_note(fa_p)

        # 1. Locked frontmatter fields
        for k in LOCKED_FM_KEYS:
            if en_fm.get(k) != fa_fm.get(k):
                print(f"[ERROR] FM_DRIFT {rel}: key={k!r} en={en_fm.get(k)!r} fa={fa_fm.get(k)!r}")
                errors += 1
        en_rels_map = {k: v for k, v in en_fm.items() if k.startswith("rel_")}
        fa_rels_map = {k: v for k, v in fa_fm.items() if k.startswith("rel_")}
        if en_rels_map != fa_rels_map:
            print(f"[ERROR] REL_DRIFT {rel}: rel_* mismatch between en/ and fa/")
            errors += 1

        # 2. Bilingual frontmatter fields
        if fa_fm.get("lang") != "fa":
            print(f"[ERROR] LANG {rel}: expected lang='fa', got {fa_fm.get('lang')!r}")
            errors += 1
        if fa_fm.get("translation_role") != "translation":
            print(f"[ERROR] ROLE {rel}: expected translation_role='translation'")
            errors += 1
        if fa_fm.get("source_lang") != "en":
            print(f"[ERROR] SRC_LANG {rel}: expected source_lang='en'")
            errors += 1
        expected_hash = body_sha256_12(en_body)
        if fa_fm.get("source_hash") != expected_hash:
            print(f"[ERROR] SRC_HASH {rel}: expected {expected_hash}, got {fa_fm.get('source_hash')!r}")
            errors += 1
        if not fa_fm.get("translators"):
            print(f"[ERROR] TRANSLATORS {rel}: missing translators list")
            errors += 1

        # 3. Structural parity (BIL-001, BIL-003, GeoGebra)
        s_en = extract_structural_tokens(en_body)
        s_fa = extract_structural_tokens(fa_body)
        if s_en["anchors"] != s_fa["anchors"]:
            print(f"[ERROR] ANCHORS {rel}: en={sorted(s_en['anchors'])} fa={sorted(s_fa['anchors'])}")
            errors += 1
        if s_en["uses_proves"] != s_fa["uses_proves"]:
            print(f"[ERROR] USES_PROVES {rel}: en={s_en['uses_proves']} fa={s_fa['uses_proves']}")
            errors += 1
        if s_en["links"] != s_fa["links"]:
            print(f"[ERROR] WIKILINKS {rel}: target/anchor mismatch")
            errors += 1
        if s_en["ggb"] != s_fa["ggb"]:
            print(f"[ERROR] GEOGEBRA {rel}: id/commands mismatch en={s_en['ggb']} fa={s_fa['ggb']}")
            errors += 1

        # 4. Math BiDi purity (BIL-002)
        for bad_eq in check_math_bidi_purity(fa_body):
            print(f"[ERROR] BIL-002 {rel}: Persian chars inside math: {bad_eq}")
            errors += 1

        # 5. Forbidden glossary terms in prose
        prose = _MATH_BLOCK_RE.sub("", _CODE_FENCE_RE.sub("", fa_body))
        title_fa = str(fa_fm.get("title_fa") or "")
        slogan_fa = str(fa_fm.get("slogan_fa") or "")
        haystack = "\n".join([title_fa, slogan_fa, prose])
        for forb, en_term in forbidden:
            if re.search(rf"(?<!\w){re.escape(forb)}(?!\w)", haystack):
                print(f"[WARN ] GLOSSARY {rel}: forbidden term {forb!r} (for {en_term!r})")
                warnings += 1

    print(f"Parity scan: {len(en_rels)} file(s), errors={errors}, warnings={warnings}")
    return 1 if errors else 0


def compute_hashes(scopes: list[str]) -> int:
    en_rels = list_md_files(EN_DIR, scopes)
    for rel in en_rels:
        _, en_body = split_note(EN_DIR / rel)
        print(f"{rel.as_posix()}  {body_sha256_12(en_body)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Check EN<->FA UMKO v2.0 bilingual parity.")
    parser.add_argument("scopes", nargs="*", help="Chapter folders or file paths relative to en/ (default: all).")
    parser.add_argument("--compute-hashes", action="store_true", help="Print source_hash for each en/ file.")
    args = parser.parse_args()
    if args.compute_hashes:
        return compute_hashes(args.scopes)
    return check_parity(args.scopes)


if __name__ == "__main__":
    raise SystemExit(main())
