"""
FastAPI to serve scraped BD mouza price data from data/ directory.
Run: uvicorn api.main:app --reload
"""

import json
from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

DATA_DIR = Path(__file__).parent.parent / "data"
app = FastAPI(title="BD Mouza Price API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def _load():
    path = DATA_DIR / "mouza_prices.json"
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return []

@app.get("/")
def root():
    stats_path = DATA_DIR / "stats.json"
    stats = json.loads(stats_path.read_text()) if stats_path.exists() else {}
    return {"name": "BD Mouza Price API", "stats": stats, "endpoints": [
        "/mouza", "/mouza/search", "/districts", "/divisions",
        "/download/mouza_prices.json", "/download/mouza_prices.csv"
    ]}

@app.get("/mouza")
def get_mouza(limit: int = Query(100, le=10000), offset: int = Query(0, ge=0)):
    data = _load()
    return {"total": len(data), "data": data[offset:offset+limit]}

@app.get("/mouza/search")
def search(district: str = None, upazila: str = None, mouza: str = None,
           land_type: str = None, q: str = None, limit: int = Query(100, le=10000)):
    data = _load()
    if district:
        data = [r for r in data if district.lower() in r.get("district","").lower()]
    if upazila:
        data = [r for r in data if upazila.lower() in r.get("upazila","").lower()]
    if mouza:
        data = [r for r in data if mouza.lower() in r.get("mouza_name","").lower()]
    if land_type:
        data = [r for r in data if land_type in r.get("land_type_name","")]
    if q:
        data = [r for r in data if q.lower() in json.dumps(r, ensure_ascii=False).lower()]
    return {"total": len(data), "data": data[:limit]}

@app.get("/districts")
def districts():
    data = _load()
    d = {}
    for r in data:
        key = r.get("district","")
        if key not in d:
            d[key] = {"district": key, "division": r.get("division",""), "upazilas": set(), "mouzas": set()}
        d[key]["upazilas"].add(r.get("upazila",""))
        d[key]["mouzas"].add(r.get("mouza_name",""))
    return [{"district": v["district"], "division": v["division"],
             "upazila_count": len(v["upazilas"]), "mouza_count": len(v["mouzas"])} for v in d.values()]

@app.get("/divisions")
def divisions():
    data = _load()
    d = {}
    for r in data:
        key = r.get("division","")
        if key not in d:
            d[key] = {"division": key, "districts": set()}
        d[key]["districts"].add(r.get("district",""))
    return [{"division": v["division"], "district_count": len(v["districts"])} for v in d.values()]

@app.get("/download/{filename}")
def download(filename: str):
    allowed = ["mouza_prices.json", "mouza_prices.csv", "stats.json"]
    if filename not in allowed:
        return {"error": f"Not found. Available: {allowed}"}
    path = DATA_DIR / filename
    if not path.exists():
        return {"error": "File not found. Run scraper first."}
    return FileResponse(path, filename=filename)
