#!/usr/bin/env python3
"""
Generates a static JSON API from scraped data.
Deployed to GitHub Pages so anyone can fetch mouza data via simple HTTP GET.

Output structure:
  static-api/
    index.json                    - API root with stats and endpoints
    stats.json                    - Dataset statistics
    districts/index.json          - All districts list
    districts/{slug}.json         - Per-district mouza data
    divisions/index.json          - All divisions list
    divisions/{slug}.json         - Per-division data
    mouza/all.json                - All mouza records (paginated)
    mouza/search-index.json       - Lightweight search index
    pdfs/index.json               - All PDF links
    infojashore/all.json          - Infojashore data
    dolilsheba/all.json           - Dolilsheba data
"""

import json
import os
from pathlib import Path
from datetime import datetime

DATA_DIR = Path("data")
OUT_DIR = Path("static-api")


def load_json(filename):
    path = DATA_DIR / filename
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return None


def save_json(rel_path, data):
    path = OUT_DIR / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))


def generate():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    stats = load_json("stats.json") or {}
    judiciary_data = load_json("mouza_prices.json") or []
    pdf_index = load_json("pdf_index.json") or []
    infojashore_data = load_json("infojashore_mouza.json") or []
    dolilsheba_data = load_json("dolilsheba_mouza_data.json") or []

    # ── Index ─────────────────────────────────────────
    save_json("index.json", {
        "name": "BD Mouza Price API",
        "description": "Bangladesh mouza-level land price data from official government sources",
        "last_updated": stats.get("last_updated", datetime.utcnow().isoformat() + "Z"),
        "stats": stats,
        "endpoints": {
            "stats": "stats.json",
            "districts": "districts/index.json",
            "divisions": "divisions/index.json",
            "all_mouza": "mouza/all.json",
            "search_index": "mouza/search-index.json",
            "pdfs": "pdfs/index.json",
            "infojashore": "infojashore/all.json",
            "dolilsheba": "dolilsheba/all.json",
        },
    })

    save_json("stats.json", stats)

    # ── Districts ─────────────────────────────────────
    districts = {}
    for r in judiciary_data:
        d = r.get("district", "unknown")
        if d not in districts:
            districts[d] = {
                "slug": d,
                "name_en": r.get("district_name_en", d),
                "division": r.get("division", ""),
                "records": [],
            }
        districts[d]["records"].append(r)

    # Also add from PDF index
    for pdf in pdf_index:
        d = pdf.get("district", "")
        if d and d not in districts:
            districts[d] = {
                "slug": d,
                "name_en": pdf.get("district_name_en", d),
                "division": pdf.get("division", ""),
                "records": [],
            }

    district_index = []
    for slug, info in sorted(districts.items()):
        district_index.append({
            "slug": slug,
            "name_en": info["name_en"],
            "division": info["division"],
            "record_count": len(info["records"]),
        })
        save_json(f"districts/{slug}.json", {
            "district": slug,
            "name_en": info["name_en"],
            "division": info["division"],
            "records": info["records"],
            "pdfs": [p for p in pdf_index if p.get("district") == slug],
        })

    save_json("districts/index.json", {"total": len(district_index), "districts": district_index})

    # ── Divisions ─────────────────────────────────────
    divisions = {}
    for d_info in district_index:
        div = d_info.get("division", "Unknown")
        if div not in divisions:
            divisions[div] = {"name": div, "districts": []}
        divisions[div]["districts"].append(d_info)

    div_list = [{"name": k, "district_count": len(v["districts"])} for k, v in sorted(divisions.items())]
    save_json("divisions/index.json", {"total": len(div_list), "divisions": div_list})

    for div_name, div_data in divisions.items():
        slug = div_name.lower().replace(" ", "-").replace("'", "")
        save_json(f"divisions/{slug}.json", div_data)

    # ── All mouza records ─────────────────────────────
    save_json("mouza/all.json", {
        "total": len(judiciary_data),
        "data": judiciary_data,
    })

    # ── Search index (lightweight) ────────────────────
    search_entries = []
    for i, r in enumerate(judiciary_data):
        entry = {
            "i": i,
            "d": r.get("district", ""),
            "a": r.get("area", ""),
            "r": r.get("raw_row", "")[:200],
        }
        search_entries.append(entry)
    save_json("mouza/search-index.json", search_entries)

    # ── PDFs ──────────────────────────────────────────
    save_json("pdfs/index.json", {"total": len(pdf_index), "pdfs": pdf_index})

    # ── Infojashore ───────────────────────────────────
    save_json("infojashore/all.json", {"total": len(infojashore_data), "data": infojashore_data})

    # ── Dolilsheba ────────────────────────────────────
    save_json("dolilsheba/all.json", {"total": len(dolilsheba_data), "data": dolilsheba_data})

    # ── CORS headers file ─────────────────────────────
    # GitHub Pages doesn't support custom headers natively,
    # but we add _headers for Cloudflare Pages compatibility
    headers_file = OUT_DIR / "_headers"
    headers_file.write_text("/*\n  Access-Control-Allow-Origin: *\n")

    print(f"Generated static API in {OUT_DIR}/")
    print(f"  Districts: {len(district_index)}")
    print(f"  Mouza records: {len(judiciary_data)}")
    print(f"  PDF links: {len(pdf_index)}")
    print(f"  Infojashore records: {len(infojashore_data)}")
    print(f"  Dolilsheba offices: {len(dolilsheba_data)}")


if __name__ == "__main__":
    generate()
