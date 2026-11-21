#!/usr/bin/env python3
"""
Deterministic Copy, Spoken-Cadence & Brand Guardrail Auditor for Beer Judge Mobile Ads.
Usage:
  python3 ~/.gemini/config/skills/marketing-copy/scripts/audit_ad_copy.py <path_to_fb_ads_config.json> [ad_id]
"""
from __future__ import annotations

import json
import re
import sys

BANNED_PATTERNS = [
    (r"side[- ]by[- ]side", "Banned UI claim: 'side-by-side' (use Batch Drawer / batch-over-batch)"),
    (r"real tasting notes", "Overpromising essay notes: use 'guided prompts' instead of 'real tasting notes'"),
    (r"bottle collars?", "Banned term: use 'stick on a bottle or growler' instead of 'bottle collar'"),
    (r"100%\s*free\s*forever|free\s*forever", "Outdated CTA: use 'Give it a try — your first few batches are on us'"),
    (r"auto[- ]?sync[^.\n]{0,30}beersmith", "Product-truth error: BeerSmith is file import only, NOT auto-sync"),
    (r"\bbjcp\b|\bcicerone\b", "Banned third-party certification trademark"),
]

SPOKEN_JARGON_PATTERNS = [
    (r"thirty[- ]six|forty[- ]three|\b\d+\.\d+\b", "Spoken decimal score: let the screen show numbers while voice states the takeaway"),
    (r"\bdiacetyl\b|\boxidation\b|\bacetaldehyde\b|\bdms\b", "Clinical off-flavor jargon in narration: keep spoken script conversational"),
    (r"appearance,\s*aroma,\s*flavor,\s*off-flavor", "4+ item brochure list in narration: cap spoken lists at 2-3 plain words"),
    (r"\bclips\[", "Leaked code identifier inside user-facing text"),
]


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"[.!?]+|\s+—\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def audit_ad(ad: dict) -> list[str]:
    issues: list[str] = []
    post_copy = ad.get("post_copy", "")
    lines = post_copy.split("\n")
    fold = "\n".join(lines[:3])

    if "see more" in post_copy.lower():
        issues.append("[POST COPY] Contains literal 'See more' text (Facebook adds this automatically).")
    if len(lines) < 3 or any(len(l) > 58 for l in lines[:3]):
        issues.append(f"[FOLD] First 3 lines should be 3 short lines (<=58 chars each); got lengths {[len(l) for l in lines[:3]]}.")
    if len(fold) > 138:
        issues.append(f"[FOLD] First 3 lines = {len(fold)} chars (>138 chars risks truncating punchline before '…See more').")

    all_text_blobs = [("post_copy", post_copy)]
    total_words = 0

    for sc in ad.get("scenes", []):
        sid = sc.get("id", "?")
        nar = sc.get("narration", "")
        words = [w for w in nar.split() if re.search(r"[A-Za-z0-9]", w)]
        total_words += len(words)
        all_text_blobs.extend([
            (f"{sid}.label", sc.get("label", "")),
            (f"{sid}.eyebrow", sc.get("eyebrow", "")),
            (f"{sid}.headline", sc.get("headline", "")),
            (f"{sid}.caption", sc.get("caption", "")),
            (f"{sid}.narration", nar),
        ])

        for sent in split_sentences(nar):
            sw = len(sent.split())
            if sw > 17:
                issues.append(f"[{sid} NARRATION] Sentence is {sw} words (>17-word breath ceiling): \"{sent}\"")
        for pat, msg in SPOKEN_JARGON_PATTERNS:
            if re.search(pat, nar, flags=re.I):
                issues.append(f"[{sid} NARRATION] {msg}")

    est_sec = round(total_words / 3.05 + len(ad.get("scenes", [])) * 1.25, 1)
    target_sec = float(ad.get("target_duration_sec") or 36.0)
    max_words = int(round(target_sec * 2.85))
    if total_words > max_words:
        issues.append(
            f"[PACING] Total spoken words = {total_words} (~{est_sec}s) — exceeds {max_words}-word ceiling for ~{int(target_sec)}s target."
        )

    for field_name, blob in all_text_blobs:
        for pat, msg in BANNED_PATTERNS:
            if re.search(pat, blob, flags=re.I):
                issues.append(f"[{field_name}] {msg}")

    return issues, total_words, est_sec, len(fold)


def main():
    if len(sys.argv) < 2:
        print("Usage: audit_ad_copy.py <fb_ads_config.json> [ad_id]")
        sys.exit(1)
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        data = json.load(f)
    target_id = sys.argv[2] if len(sys.argv) > 2 else None
    for ad in data.get("ads", []):
        if target_id and ad.get("id") != target_id:
            continue
        issues, words, est_sec, fold_len = audit_ad(ad)
        print(f"=== {ad.get('id')} : {ad.get('title')} ===")
        print(f"  Spoken words: {words} (~{est_sec}s est.) | 3-Line Fold: {fold_len} chars")
        if not issues:
            print("  ✅ PASS (0 copy/pacing/guardrail issues)")
        else:
            for iss in issues:
                print(f"  ⚠️  {iss}")


if __name__ == "__main__":
    main()
