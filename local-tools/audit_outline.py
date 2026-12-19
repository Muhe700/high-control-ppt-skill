#!/usr/bin/env python3
"""Deterministic quality, citation-closure, and density audit tool for PPT outlines."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


LAYOUT_LEAK_PATTERNS: List[Tuple[str, str]] = [
    ("hex_color", r"#[0-9A-Fa-f]{6}\b"),
    (
        "layout_keyword",
        r"(?:配色|字体|字号|字重|排版建议|布局草图|左图右文|右图左文|双栏布局|卡片圆角|投影效果|阴影效果|背景图建议|动画效果|切换动画|进入动画|口播稿|讲者旁白|演讲备注)",
    ),
]


def parse_slides(text: str) -> List[Dict]:
    slides: List[Dict] = []
    current: Dict | None = None
    for idx, raw_line in enumerate(text.splitlines(), 1):
        stripped = raw_line.strip()
        m = re.match(r"^##\s+(P\d+)\b", stripped)
        if m:
            if current is not None:
                slides.append(current)
            current = {
                "id": m.group(1),
                "start_line": idx,
                "eyebrow": "",
                "title": "",
                "lines": [],
            }
            continue
        if current is None:
            continue
        current["lines"].append((idx, raw_line))
        if not current["eyebrow"] and stripped.startswith("### "):
            current["eyebrow"] = stripped[4:].strip()
        elif not current["title"] and stripped.startswith("# "):
            current["title"] = stripped[2:].strip()
    if current is not None:
        slides.append(current)
    return slides


def is_ref_slide(slide: Dict) -> bool:
    return "参考文献" in slide["title"] or "参考文献" in slide["eyebrow"]


def expand_cite_tokens(text: str) -> Set[int]:
    cites: Set[int] = set()
    for group in re.findall(r"\[([0-9,\-\s]+)\]", text):
        for part in group.split(","):
            part = part.strip()
            if "-" in part:
                bounds = [p.strip() for p in part.split("-", 1)]
                if len(bounds) == 2 and bounds[0].isdigit() and bounds[1].isdigit():
                    a, b = int(bounds[0]), int(bounds[1])
                    if a <= b:
                        cites.update(range(a, b + 1))
            elif part.isdigit():
                cites.add(int(part))
    return cites


def is_footer_cite_line(stripped: str) -> bool:
    return bool(re.match(r"^\[[0-9]+\]\s+[A-Za-z\u4e00-\u9fff]", stripped))


def check_layout_leaks(slides: List[Dict]) -> List[Dict]:
    hits = []
    for s in slides:
        if is_ref_slide(s):
            continue
        for ln, raw in s["lines"]:
            for kind, pat in LAYOUT_LEAK_PATTERNS:
                m = re.search(pat, raw)
                if m:
                    hits.append(
                        {
                            "slide": s["id"],
                            "line": ln,
                            "kind": kind,
                            "match": m.group(0),
                            "text": raw.strip(),
                        }
                    )
    return hits


def check_tables(slides: List[Dict]) -> List[Dict]:
    errors = []
    for s in slides:
        table_rows = [(ln, raw.strip()) for ln, raw in s["lines"] if raw.strip().startswith("|")]
        if not table_rows:
            continue
        counts = {row.count("|") for _, row in table_rows}
        if len(counts) != 1:
            errors.append(
                {
                    "slide": s["id"],
                    "line": table_rows[0][0],
                    "column_pipe_counts": sorted(counts),
                }
            )
    return errors


def check_citations(slides: List[Dict]) -> Dict:
    inline_all: Set[int] = set()
    footer_all: Set[int] = set()
    bib_nums: List[int] = []
    per_slide_mismatches = []

    for s in slides:
        if is_ref_slide(s):
            for _, raw in s["lines"]:
                m = re.match(r"^-\s*\[(\d+)\]\s+", raw.strip())
                if m:
                    bib_nums.append(int(m.group(1)))
            continue

        s_inline: Set[int] = set()
        s_footer: Set[int] = set()
        for _, raw in s["lines"]:
            st = raw.strip()
            if is_footer_cite_line(st):
                s_footer.update(int(x) for x in re.findall(r"\[(\d+)\]", st))
            else:
                s_inline.update(expand_cite_tokens(st))

        inline_all.update(s_inline)
        footer_all.update(s_footer)
        if s_inline != s_footer:
            per_slide_mismatches.append(
                {
                    "slide": s["id"],
                    "inline_only": sorted(s_inline - s_footer),
                    "footer_only": sorted(s_footer - s_inline),
                }
            )

    bib_set = set(bib_nums)
    expected_seq = list(range(1, len(bib_nums) + 1))
    return {
        "inline_count": len(inline_all),
        "bib_count": len(bib_nums),
        "bib_is_sequential": bib_nums == expected_seq,
        "per_slide_mismatches": per_slide_mismatches,
        "missing_from_bib": sorted(inline_all - bib_set),
        "uncited_in_bib": sorted(bib_set - inline_all),
        "footer_missing_from_bib": sorted(footer_all - bib_set),
    }


def check_parens(slides: List[Dict]) -> List[Dict]:
    warnings = []
    for s in slides:
        if is_ref_slide(s):
            continue
        for ln, raw in s["lines"]:
            st = raw.strip()
            if not st or st.startswith("#") or st.startswith("---") or is_footer_cite_line(st):
                continue
            pairs = re.findall(r"（([^（）]+)）|\(([^()]+)\)", st)
            long_inner = [p[0] or p[1] for p in pairs if len(p[0] or p[1]) >= 18]
            if len(pairs) >= 2 or long_inner:
                warnings.append(
                    {
                        "slide": s["id"],
                        "line": ln,
                        "pair_count": len(pairs),
                        "long_inner": long_inner,
                        "text": st,
                    }
                )
    return warnings


def check_density_and_sequence(
    slides: List[Dict], max_bullets: int, max_chars: int, target_minutes: float | None
) -> Dict:
    expected_ids = [f"P{i:02d}" for i in range(1, len(slides) + 1)]
    actual_ids = [s["id"] for s in slides]

    spoken_slides = [s for s in slides if not is_ref_slide(s)]
    density_warnings = []
    for s in spoken_slides:
        if s["id"] == "P01" or "脉络" in s["title"] or "目录" in s["title"]:
            continue
        bullets = 0
        body_chars = 0
        for _, raw in s["lines"]:
            st = raw.strip()
            if (
                not st
                or st.startswith("#")
                or st == "---"
                or is_footer_cite_line(st)
                or st.startswith("|")
            ):
                continue
            if re.match(r"^(?:[-*]|\d+\.)\s+", st):
                bullets += 1
            clean = re.sub(r"[*_`>\[\]0-9,\-\s]+", "", st)
            body_chars += len(clean)
        if bullets > max_bullets or body_chars > max_chars:
            density_warnings.append(
                {
                    "slide": s["id"],
                    "title": s["title"],
                    "bullets": bullets,
                    "body_chars": body_chars,
                }
            )

    pace = None
    if target_minutes and spoken_slides:
        pace = round(target_minutes / len(spoken_slides), 2)

    return {
        "total_slides": len(slides),
        "spoken_slides": len(spoken_slides),
        "minutes_per_spoken_slide": pace,
        "sequence_valid": actual_ids == expected_ids,
        "actual_ids": actual_ids,
        "density_warnings": density_warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit PPT outline markdown.")
    parser.add_argument("path", help="Path to PPT outline markdown file.")
    parser.add_argument("--target-minutes", type=float, default=None, help="Target talk duration in minutes.")
    parser.add_argument("--max-bullets", type=int, default=5, help="Max non-agenda bullets warning threshold.")
    parser.add_argument("--max-chars", type=int, default=180, help="Max non-table body chars warning threshold.")
    parser.add_argument("--ghost-deck", action="store_true", help="Print Ghost Deck action-title sequence.")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()

    p = Path(args.path)
    text = p.read_text(encoding="utf-8")
    slides = parse_slides(text)

    seq_density = check_density_and_sequence(slides, args.max_bullets, args.max_chars, args.target_minutes)
    leaks = check_layout_leaks(slides)
    table_errors = check_tables(slides)
    citations = check_citations(slides)
    parens_warnings = check_parens(slides)

    hard_errors = (
        not seq_density["sequence_valid"]
        or bool(leaks)
        or bool(table_errors)
        or bool(citations["per_slide_mismatches"])
        or bool(citations["missing_from_bib"])
        or bool(citations["uncited_in_bib"])
        or not citations["bib_is_sequential"]
    )

    report = {
        "file": str(p),
        "hard_errors_found": hard_errors,
        "sequence_and_density": seq_density,
        "layout_leaks": leaks,
        "table_errors": table_errors,
        "citations": citations,
        "parens_warnings": parens_warnings,
        "ghost_deck": [
            {"id": s["id"], "eyebrow": s["eyebrow"], "title": s["title"]} for s in slides
        ],
    }

    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"File: {p}")
        print(
            f"Slides: {seq_density['total_slides']} total / {seq_density['spoken_slides']} spoken "
            f"(sequence_valid={seq_density['sequence_valid']})"
        )
        if seq_density["minutes_per_spoken_slide"] is not None:
            print(
                f"Pace: {seq_density['minutes_per_spoken_slide']} min/slide "
                f"(target {args.target_minutes} min; ~1.0-1.3 min/slide for 30m full deck, ~0.5-0.7 min/slide for 12-15m skeleton)"
            )
        print(f"Layout/visual leaks: {len(leaks)}")
        for item in leaks:
            print(f"  - [{item['slide']} L{item['line']}] {item['kind']}: {item['match']}")
        print(f"Table column errors: {len(table_errors)}")
        for item in table_errors:
            print(f"  - [{item['slide']} L{item['line']}] pipe counts: {item['column_pipe_counts']}")
        print(
            f"Citations: inline={citations['inline_count']}, bib={citations['bib_count']}, "
            f"sequential={citations['bib_is_sequential']}, "
            f"per_slide_mismatch={len(citations['per_slide_mismatches'])}, "
            f"missing_from_bib={citations['missing_from_bib']}, "
            f"uncited_in_bib={citations['uncited_in_bib']}"
        )
        print(f"Density warnings (>{args.max_bullets} bullets or >{args.max_chars} chars): {len(seq_density['density_warnings'])}")
        for item in seq_density["density_warnings"]:
            print(f"  - [{item['slide']}] bullets={item['bullets']}, chars={item['body_chars']} | {item['title']}")
        print(f"Parenthesis warnings: {len(parens_warnings)}")
        for item in parens_warnings:
            print(f"  - [{item['slide']} L{item['line']}] pairs={item['pair_count']} | {item['text']}")
        if args.ghost_deck:
            print("\n=== Ghost Deck Sequence ===")
            for g in report["ghost_deck"]:
                eb = f"[{g['eyebrow']}] " if g["eyebrow"] else ""
                print(f"{g['id']} {eb}{g['title']}")

    return 1 if hard_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
