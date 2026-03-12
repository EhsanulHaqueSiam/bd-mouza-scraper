#!/usr/bin/env python3
"""
BD Mouza Price Scraper - Main Entry Point
Runs Playwright browser scraper on infojashore.com to get mouza-level
land price data for all available districts.

Usage:
    python scrape.py                  # Full scrape
    python scrape.py --sample         # Quick test (2 mouzas per upazila)
    python scrape.py --consolidate    # Just rebuild consolidated output
"""

import json
from pathlib import Path
from datetime import datetime, timezone

DATA_DIR = Path("data")


def run_scraper(sample=False):
    from scrapers.dlrms_scraper import scrape_all
    return scrape_all(headless=True, sample_only=sample)


def build_stats():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    prices_file = DATA_DIR / "mouza_prices.json"

    if not prices_file.exists():
        print("No data found. Run scraper first.")
        return

    with open(prices_file, encoding="utf-8") as f:
        data = json.load(f)

    # Compute stats
    divisions = set(r.get("division", "") for r in data)
    districts = set(r.get("district", "") for r in data)
    upazilas = set(r.get("upazila", "") for r in data)
    mouzas = set(r.get("mouza_name", "") for r in data)

    stats = {
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "total_records": len(data),
        "divisions": len(divisions),
        "districts": len(districts),
        "upazilas": len(upazilas),
        "unique_mouzas": len(mouzas),
        "source": "infojashore.com (via Playwright browser automation)",
        "coverage_note": "Currently covers Khulna division (10 districts). Other divisions pending data availability on source.",
    }

    with open(DATA_DIR / "stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
    print(f"Stats: {json.dumps(stats, indent=2, ensure_ascii=False)}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="BD Mouza Price Scraper")
    parser.add_argument("--sample", action="store_true", help="Quick test with 2 mouzas per upazila")
    parser.add_argument("--consolidate", action="store_true", help="Just rebuild stats from existing data")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if args.consolidate:
        build_stats()
        return

    run_scraper(sample=args.sample)
    build_stats()
    print("\nScraping complete!")


if __name__ == "__main__":
    main()
