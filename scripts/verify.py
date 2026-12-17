#!/usr/bin/env python3
"""Offline validator and deterministic llms-full.txt generator for mv3-stripe-licensing-llms.

Uses only the Python standard library.

Usage:
    python3 scripts/verify.py --write-full
    python3 scripts/verify.py --check
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW_BASE = "https://raw.githubusercontent.com/benthepythondev00/mv3-stripe-licensing-llms/main"
GUMROAD_URL = "https://benthepythondev.gumroad.com/l/hwrbbv"
OSS_LITE_URL = "https://github.com/benthepythondev00/mv3-stripe-license-lite"
FORBIDDEN_HOSTS = (
    "benthepythondev00.github.io",
    "listingrail.com",
)
FORBIDDEN_CHARS = (
    "\u2014",  # em dash
    "\u2013",  # en dash
)
AI_TELL_PHRASES = (
    "delve into",
    "unlock the power",
    "game-changer",
    "revolutionize",
    "seamless integration",
    "comprehensive suite",
    "in today's fast-paced",
    "elevate your",
)


def load_json(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_llms_full(catalog: dict) -> str:
    product = catalog["product"]
    parts = [
        f"# {product['name']} (Full Reference)",
        "",
        f"> Snapshot date: {catalog['snapshot_date']}. Commercial checkout: {catalog['links']['gumroad_listing']}. "
        f"Free MIT helper: {catalog['links']['oss_lite_repo']}.",
        "",
    ]
    for twin in catalog["docs"]["twins"]:
        fname = twin["file"]
        text = (ROOT / fname).read_text(encoding="utf-8").strip()
        parts.append(f"---\n<!-- source: {fname} -->\n")
        parts.append(text)
        parts.append("")
    return "\n".join(parts).rstrip() + "\n"


def check_text_hygiene(label: str, text: str, errors: list[str]) -> None:
    for ch in FORBIDDEN_CHARS:
        if ch in text:
            errors.append(f"{label}: contains forbidden dash character U+{ord(ch):04X}")
    lower = text.lower()
    for phrase in AI_TELL_PHRASES:
        if phrase in lower:
            errors.append(f"{label}: contains AI-tell phrase {phrase!r}")
    for host in FORBIDDEN_HOSTS:
        if host in lower:
            errors.append(f"{label}: contains forbidden host {host!r}")


def validate_bundle() -> tuple[list[str], dict]:
    errors: list[str] = []
    catalog_path = ROOT / "catalog.json"
    schema_path = ROOT / "schema.json"
    llms_path = ROOT / "llms.txt"
    full_path = ROOT / "llms-full.txt"
    readme_path = ROOT / "README.md"
    license_path = ROOT / "LICENSE"

    for req in (catalog_path, schema_path, llms_path, full_path, readme_path, license_path):
        if not req.is_file():
            errors.append(f"missing required file: {req.name}")
    if errors:
        return errors, {}

    catalog = load_json(catalog_path)
    schema = load_json(schema_path)
    llms_txt = llms_path.read_text(encoding="utf-8")
    llms_full = full_path.read_text(encoding="utf-8")
    readme_txt = readme_path.read_text(encoding="utf-8")

    # Links & pricing consistency
    if catalog["links"]["gumroad_listing"] != GUMROAD_URL:
        errors.append("catalog.json links.gumroad_listing mismatch")
    if catalog["links"]["oss_lite_repo"] != OSS_LITE_URL:
        errors.append("catalog.json links.oss_lite_repo mismatch")
    if catalog["links"]["raw_base"] != RAW_BASE:
        errors.append("catalog.json links.raw_base mismatch")

    tiers = {t["id"]: t for t in catalog["pricing"]["tiers"]}
    if tiers.get("solo", {}).get("price_cents") != 3900:
        errors.append("solo tier price_cents must be 3900")
    if tiers.get("team", {}).get("price_cents") != 11900:
        errors.append("team tier price_cents must be 11900")
    if tiers.get("oss_lite", {}).get("price_cents") != 0:
        errors.append("oss_lite tier price_cents must be 0")

    # Twins exist and are referenced in llms.txt and README.md
    twins = catalog["docs"]["twins"]
    if len(twins) < 9:
        errors.append(f"expected at least 9 twins, found {len(twins)}")

    for twin in twins:
        fname = twin["file"]
        tpath = ROOT / fname
        if not tpath.is_file():
            errors.append(f"missing twin file: {fname}")
            continue
        content = tpath.read_text(encoding="utf-8")
        if not content.startswith("# "):
            errors.append(f"{fname}: must start with H1 heading")
        if "\n> " not in content:
            errors.append(f"{fname}: must include an answer-first blockquote summary")
        if len(content) < 400:
            errors.append(f"{fname}: content too thin ({len(content)} chars)")
        check_text_hygiene(fname, content, errors)

        raw_url = f"{RAW_BASE}/{fname}"
        if raw_url not in llms_txt:
            errors.append(f"llms.txt missing raw link to {fname}")
        if fname not in readme_txt:
            errors.append(f"README.md missing inventory mention of {fname}")

    for label, text in (
        ("llms.txt", llms_txt),
        ("llms-full.txt", llms_full),
        ("README.md", readme_txt),
        ("catalog.json", catalog_path.read_text(encoding="utf-8")),
        ("schema.json", schema_path.read_text(encoding="utf-8")),
    ):
        check_text_hygiene(label, text, errors)

    # Machine-readable file links in llms.txt
    for mf in ("llms-full.txt", "catalog.json", "schema.json"):
        if f"{RAW_BASE}/{mf}" not in llms_txt:
            errors.append(f"llms.txt missing link to {mf}")

    # Attribution links
    for label, text in (("llms.txt", llms_txt), ("README.md", readme_txt)):
        if GUMROAD_URL not in text:
            errors.append(f"{label} missing Gumroad checkout link")
        if OSS_LITE_URL not in text:
            errors.append(f"{label} missing OSS lite GitHub link")

    # llms-full.txt deterministic sync
    expected_full = build_llms_full(catalog)
    if llms_full != expected_full:
        errors.append("llms-full.txt is out of sync; run python3 scripts/verify.py --write-full")

    # JSON-LD schema checks
    graph = schema.get("@graph", [])
    by_type = {node.get("@type"): node for node in graph if isinstance(node, dict)}
    product_node = by_type.get("Product")
    faq_node = by_type.get("FAQPage")
    code_node = by_type.get("SoftwareSourceCode")
    if not product_node:
        errors.append("schema.json missing Product node")
    else:
        if "aggregateRating" in product_node or "review" in product_node:
            errors.append("schema.json must not invent ratings or reviews")
        offers = product_node.get("offers", [])
        prices = sorted(str(o.get("price")) for o in offers)
        if prices != ["119.00", "39.00"]:
            errors.append(f"schema.json Product offers prices mismatch: {prices}")
    if not code_node:
        errors.append("schema.json missing SoftwareSourceCode node")
    if not faq_node:
        errors.append("schema.json missing FAQPage node")
    else:
        schema_qas = [
            (q.get("name"), q.get("acceptedAnswer", {}).get("text"))
            for q in faq_node.get("mainEntity", [])
        ]
        catalog_qas = [(f["question"], f["answer"]) for f in catalog["faq"]]
        if schema_qas != catalog_qas:
            errors.append("schema.json FAQPage entries do not match catalog.json faq verbatim")

    # faq.md parity with catalog.json
    faq_md = (ROOT / "faq.md").read_text(encoding="utf-8")
    for item in catalog["faq"]:
        if f"## {item['question']}" not in faq_md:
            errors.append(f"faq.md missing question heading: {item['question']}")
        if item["answer"] not in faq_md:
            errors.append(f"faq.md missing verbatim answer for: {item['question']}")

    # No duplicate raw URLs in llms.txt core section
    raw_links = re.findall(rf"{re.escape(RAW_BASE)}/[a-zA-Z0-9._-]+", llms_txt)
    if len(raw_links) != len(set(raw_links)):
        errors.append("llms.txt contains duplicate raw URLs")

    stats = {
        "twins": len(twins),
        "faq": len(catalog["faq"]),
        "comparison": len(catalog["comparison"]),
        "llms_chars": len(llms_txt),
        "full_chars": len(llms_full),
    }
    return errors, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate mv3-stripe-licensing-llms bundle")
    parser.add_argument("--write-full", action="store_true", help="Regenerate llms-full.txt")
    parser.add_argument("--check", action="store_true", help="Validate all bundle files")
    args = parser.parse_args()

    if args.write_full:
        catalog = load_json(ROOT / "catalog.json")
        (ROOT / "llms-full.txt").write_text(build_llms_full(catalog), encoding="utf-8")
        print("Wrote llms-full.txt")

    if args.check or not args.write_full:
        errors, stats = validate_bundle()
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(
            f"OK: {stats['twins']} Markdown twins, {stats['faq']} FAQ entries, "
            f"{stats['comparison']} comparison rows, llms.txt {stats['llms_chars']} chars, "
            f"llms-full.txt {stats['full_chars']} chars."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
