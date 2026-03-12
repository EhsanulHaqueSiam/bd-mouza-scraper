# BD Mouza Price Data

Scraped mouza-level land price data for Bangladesh. Data is collected from official government-adjacent sources using browser automation (Playwright).

## Data Structure

Each record in `data/mouza_prices.json`:

```json
{
  "division": "খুলনা",
  "district": "যশোর",
  "upazila": "যশোর সদর",
  "mouza_id": "145",
  "mouza_name": "কাদিরপাড়া",
  "land_type_id": "baastu",
  "land_type_name": "বাস্তু",
  "price_per_shotok_bn": "৭,২৭৩",
  "price_per_shotok": 7273.0
}
```

| Field | Description |
|-------|-------------|
| `division` | Division name (বিভাগ) |
| `district` | District/Zilla name (জেলা) |
| `upazila` | Upazila/Thana name (উপজেলা) |
| `mouza_id` | Unique mouza identifier |
| `mouza_name` | Mouza name in Bengali (মৌজা) |
| `land_type_id` | Land classification key (e.g. `baastu`, `danga`, `pukur`) |
| `land_type_name` | Land classification in Bengali (জমির শ্রেণী) |
| `price_per_shotok_bn` | Price per shotok in Bengali numerals |
| `price_per_shotok` | Price per shotok in BDT (float) |

### Land Types (জমির শ্রেণী)

| ID | Bengali | English |
|----|---------|---------|
| `baastu` | বাস্তু | Residential |
| `danga` | ডাঙ্গা | Highland |
| `pukur` | পুকুর | Pond |
| `bashjhar` | বাঁশঝাড় | Bamboo grove |
| `bagan` | বাগান | Garden/Orchard |
| `dhani` | ধানী | Paddy land |
| `bilan` | বিলান | Wetland |
| `doba` | ডোবা | Low-lying land |
| `bazar` | বাজার | Market |
| `dokan` | দোকান | Shop |

## Using the Data

### Option 1: Direct JSON file

Download `data/mouza_prices.json` and use it directly:

**Python:**
```python
import json

with open("data/mouza_prices.json", encoding="utf-8") as f:
    data = json.load(f)

# Find all mouzas in Jessore Sadar
jessore = [r for r in data if r["upazila"] == "যশোর সদর"]

# Get residential (বাস্তু) prices for a specific mouza
prices = [r for r in data if r["mouza_name"] == "কাদিরপাড়া" and r["land_type_id"] == "baastu"]
```

**JavaScript:**
```js
const data = await fetch("https://raw.githubusercontent.com/YOUR_USER/bd-mouza-scraper/main/data/mouza_prices.json")
  .then(r => r.json());

// Search by mouza name
const results = data.filter(r => r.mouza_name.includes("কাদিরপাড়া"));
```

### Option 2: REST API (self-hosted)

```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
# API available at http://localhost:8000
```

**Endpoints:**

| Endpoint | Description | Example |
|----------|-------------|---------|
| `GET /` | API info + stats | |
| `GET /mouza` | All records (paginated) | `?limit=50&offset=0` |
| `GET /mouza/search` | Filter records | `?district=যশোর&land_type=বাস্তু` |
| `GET /districts` | List districts with counts | |
| `GET /divisions` | List divisions | |
| `GET /download/mouza_prices.json` | Download raw JSON | |
| `GET /download/mouza_prices.csv` | Download raw CSV | |

**Search examples:**

```bash
# All mouzas in Jessore district
curl "http://localhost:8000/mouza/search?district=যশোর"

# Residential land in a specific upazila
curl "http://localhost:8000/mouza/search?upazila=যশোর%20সদর&land_type=বাস্তু"

# Search by mouza name
curl "http://localhost:8000/mouza/search?mouza=কাদিরপাড়া"

# Full text search
curl "http://localhost:8000/mouza/search?q=শাহবাজপুর"
```

### Option 3: GitHub Pages static API

After enabling GitHub Pages, the data is served as static JSON files:

```
https://YOUR_USER.github.io/bd-mouza-scraper/index.json
https://YOUR_USER.github.io/bd-mouza-scraper/mouza/all.json
https://YOUR_USER.github.io/bd-mouza-scraper/districts/index.json
https://YOUR_USER.github.io/bd-mouza-scraper/districts/jessore.json
```

## Running the Scraper

```bash
pip install -r requirements.txt
python -m playwright install --with-deps chromium

# Quick test (2 mouzas per upazila)
python scrape.py --sample

# Full scrape (takes a while - thousands of mouzas)
python scrape.py
```

The scraper uses Playwright to automate a browser, clicking through each division > district > upazila > mouza and reading the government-set price for each land type.

## GitHub Actions

The scraper runs automatically via GitHub Actions:
- **Schedule:** Yearly on Jan 1 (mouza rates typically update annually)
- **Manual:** Trigger from Actions tab with optional `--sample` flag

Data is auto-committed back to the repo after each scrape.

## Coverage

Currently: **Khulna division** (10 districts, ~80 upazilas)

| District | Bengali |
|----------|---------|
| Jessore | যশোর |
| Kushtia | কুষ্টিয়া |
| Khulna | খুলনা |
| Chuadanga | চুয়াডাঙ্গা |
| Jhenaidah | ঝিনাইদহ |
| Narail | নড়াইল |
| Magura | মাগুরা |
| Meherpur | মেহেরপুর |
| Bagerhat | বাগেরহাট |
| Satkhira | সাতক্ষীরা |

Source: [infojashore.com/mowjarate](https://www.infojashore.com/mowjarate)

## Data Source

Government-set minimum market prices (সর্বনিম্ন বাজারমূল্য / mouza rate) used for land registration. These are the floor prices below which no land transaction can be registered.
