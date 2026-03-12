"""
Playwright-based scraper for infojashore.com mouza rate data.
Gets mouza names, IDs, land types, and PRICES via browser automation.

Coverage: Khulna division (10 districts, ~80 upazilas, thousands of mouzas)
"""

import json
import csv
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

DATA_DIR = Path("data")
URL = "https://www.infojashore.com/mowjarate"


def scrape_all(headless=True, sample_only=False):
    """
    Full browser-based scrape of mouza data with prices.
    sample_only=True limits to first 2 mouzas per upazila for testing.
    """
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    all_data = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
        )
        page.goto(URL, timeout=30000)
        page.wait_for_load_state("networkidle")
        print("Page loaded")

        # Get all divisions (8 total, but only Khulna has data)
        div_buttons = page.locator(".div.rounded.thick").all()
        division_names = [btn.inner_text().strip() for btn in div_buttons]
        print(f"Divisions: {division_names}")

        # For each division, get districts and drill down
        for div_idx, div_btn in enumerate(div_buttons):
            div_name = division_names[div_idx]
            div_btn.click()
            page.wait_for_timeout(1500)

            # Check if districts changed
            dis_buttons = page.locator(".dis.rounded.thick").all()
            if not dis_buttons:
                print(f"  {div_name}: no districts (skipping)")
                continue

            district_names = [btn.inner_text().strip() for btn in dis_buttons]
            print(f"\n{'='*60}")
            print(f"Division: {div_name} ({len(district_names)} districts)")
            print(f"{'='*60}")

            for dis_idx, dis_btn in enumerate(dis_buttons):
                dis_name = district_names[dis_idx]
                # Re-locate buttons (DOM may have changed)
                dis_buttons = page.locator(".dis.rounded.thick").all()
                if dis_idx >= len(dis_buttons):
                    break
                dis_buttons[dis_idx].click()
                page.wait_for_timeout(1000)

                upo_buttons = page.locator(".upo.rounded.thick").all()
                if not upo_buttons:
                    print(f"  {dis_name}: no upazilas")
                    continue

                upa_names = [btn.inner_text().strip() for btn in upo_buttons]
                print(f"\n  District: {dis_name} ({len(upa_names)} upazilas)")

                for upa_idx, upa_name in enumerate(upa_names):
                    upo_buttons = page.locator(".upo.rounded.thick").all()
                    if upa_idx >= len(upo_buttons):
                        break
                    upo_buttons[upa_idx].click()
                    page.wait_for_timeout(1500)

                    # Get mouzas from select
                    mouza_select = page.locator("#mowjaname")
                    mouza_opts = mouza_select.locator("option").all()
                    mouzas = []
                    for opt in mouza_opts:
                        val = opt.get_attribute("value")
                        text = opt.inner_text().strip()
                        if val and text:
                            mouzas.append({"id": val, "name": text})

                    # Get land types
                    shr_els = page.locator(".shr").all()
                    land_types = []
                    for shr in shr_els:
                        lt_id = shr.get_attribute("data-id")
                        lt_name = shr.get_attribute("data-value")
                        if lt_id and lt_name:
                            land_types.append({"id": lt_id, "name": lt_name})

                    print(f"    {upa_name}: {len(mouzas)} mouzas, {len(land_types)} land types")

                    mouza_limit = mouzas[:2] if sample_only else mouzas

                    for mouza in mouza_limit:
                        mouza_select.select_option(value=mouza["id"])
                        page.wait_for_timeout(200)

                        for lt in land_types:
                            shr_el = page.locator(f".shr[data-id='{lt['id']}']")
                            if shr_el.count() == 0:
                                continue
                            shr_el.click()
                            page.wait_for_timeout(400)

                            price_raw = page.locator(".shotok_rate").input_value()

                            all_data.append({
                                "division": div_name,
                                "district": dis_name,
                                "upazila": upa_name,
                                "mouza_id": mouza["id"],
                                "mouza_name": mouza["name"],
                                "land_type_id": lt["id"],
                                "land_type_name": lt["name"],
                                "price_per_shotok_bn": price_raw,
                                "price_per_shotok": _bn_to_en_number(price_raw),
                            })

                        if len(all_data) % 200 == 0:
                            print(f"      ... {len(all_data)} records")
                            _save(all_data)

                    _save(all_data)

        browser.close()

    _save(all_data)
    print(f"\nDone! Total records: {len(all_data)}")
    return all_data


def _bn_to_en_number(bn_str: str) -> float | None:
    """Convert Bengali number string like '১,৬৫,৯১৯' to float."""
    if not bn_str:
        return None
    bn_digits = "০১২৩৪৫৬৭৮৯"
    en_digits = "0123456789"
    result = bn_str
    for bn, en in zip(bn_digits, en_digits):
        result = result.replace(bn, en)
    result = result.replace(",", "")
    try:
        return float(result)
    except ValueError:
        return None


def _save(data: list[dict]):
    if not data:
        return
    json_file = DATA_DIR / "mouza_prices.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    csv_file = DATA_DIR / "mouza_prices.csv"
    keys = list(data[0].keys())
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)


if __name__ == "__main__":
    import sys
    sample = "--sample" in sys.argv
    headless = "--headed" not in sys.argv
    scrape_all(headless=headless, sample_only=sample)
