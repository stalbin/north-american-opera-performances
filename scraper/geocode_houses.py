#!/usr/bin/env python3
"""
Bygger data/hus-koordinater.json: en position per operahus, för appens karta och "Nära mig".

Källa: OpenStreetMap via Nominatim (ODbL), en fråga per hus med en dryg sekunds paus, enligt Nominatims regler
(https://operations.osmfoundation.org/policies/nominatim/). Husen flyttar inte, så filen görs bara om när hus läggs
till; run.py läser filen och frågar aldrig själv:

  python3 scraper/geocode_houses.py           # bara hus som saknas i filen
  python3 scraper/geocode_houses.py --all     # alla hus igen
  python3 scraper/geocode_houses.py --approx  # försök igen med hus som bara har ortens position

Hittas inte huset (eller ligger träffen långt från orten) används ortens position, märkt approx.
Positioner kan rättas för hand i HAND nedan; de skrivs då över filens värden.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from houses import HOUSES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "hus-koordinater.json"
URL = "https://nominatim.openstreetmap.org/search"
UA = "north-american-opera-performances-geocoder/1.0 (+https://github.com/stalbin/north-american-opera-performances)"
MAX_KM = 25  # en träff längre bort från orten än så räknas som fel

# Rättelser för hand: id -> (lat, lon). Operasällskapen heter inte som scenen de spelar på, så här står
# huvudscenen (sökt i OpenStreetMap på scenens namn).
HAND: dict[str, tuple[float, float]] = {
    "la-opera": (34.05661, -118.24892),  # Dorothy Chandler Pavilion
    "sf-opera": (37.77854, -122.42093),  # War Memorial Opera House
    "houston-grand-opera": (29.76335, -95.36562),  # Wortham Center
    "washington-national-opera": (38.89574, -77.05576),  # Kennedy Center
    "dallas-opera": (32.79095, -96.79801),  # Winspear Opera House
    "san-diego-opera": (32.71731, -117.16242),  # San Diego Civic Theatre
    "atlanta-opera": (33.8826, -84.4665),  # Cobb Energy Performing Arts Centre
    "cincinnati-opera": (39.10939, -84.51919),  # Music Hall
    "austin-opera": (30.26026, -97.75124),  # Long Center
    "palm-beach-opera": (26.7069, -80.06007),  # Kravis Center
    "virginia-opera": (36.85823, -76.28994),  # Harrison Opera House
    "chicago-opera-theater": (41.88389, -87.6219),  # Harris Theater
    "des-moines-metro-opera": (41.36621, -93.56605),  # Simpson College, Indianola, Iowa
    "canadian-opera-company": (43.6506, -79.3856),  # Four Seasons Centre
    "vancouver-opera": (49.28031, -123.11316),  # Queen Elizabeth Theatre
    "calgary-opera": (51.06254, -114.09252),  # Southern Alberta Jubilee Auditorium
    "edmonton-opera": (53.52179, -113.52878),  # Northern Alberta Jubilee Auditorium
    "opera-de-quebec": (46.80628, -71.22173),  # Grand Théâtre de Québec
    "manitoba-opera": (49.89941, -97.13704),  # Centennial Concert Hall
    "pacific-opera-victoria": (48.42317, -123.36232),  # Royal Theatre
    "opera-atelier": (43.65303, -79.37929),  # Elgin Theatre
    "opera-bellas-artes": (19.4355, -99.14126),  # Palacio de Bellas Artes
}

_last = 0.0


def search(q: str, country: str) -> tuple[float, float] | None:
    global _last
    wait = 1.2 - (time.time() - _last)
    if wait > 0:
        time.sleep(wait)
    _last = time.time()
    cc = {"UK": "gb", "EL": "gr"}.get(country, country.lower())
    try:
        r = requests.get(URL, params={"q": q, "format": "jsonv2", "limit": 1, "countrycodes": cc},
                         headers={"User-Agent": UA, "Accept-Language": "en"}, timeout=30)
    except requests.RequestException as e:
        print(f"  fel: {e}", file=sys.stderr)
        return None
    if r.status_code in (403, 429):
        sys.exit(f"Nominatim svarade {r.status_code}: avbryter (försök igen senare)")
    if r.status_code != 200:
        return None
    hits = r.json()
    return (float(hits[0]["lat"]), float(hits[0]["lon"])) if hits else None


def variants(name: str) -> list[str]:
    """Husets namn och enklare former: utan parentes, före "&" och det som står i parentesen
    (namnen har ibland en andra scen eller en förklaring i parentes med)."""
    import re
    out = [name]
    bare = re.sub(r"\s*\([^)]*\)", "", name).strip()
    out.append(bare)
    out.append(re.split(r"\s+(?:&|och|und|et|e|y|m\.fl\.)\s+", bare)[0].strip())
    out += [x.strip() for x in re.findall(r"\(([^)]*)\)", name)]
    seen, res = set(), []
    for v in out:
        if v and v.lower() not in seen:
            seen.add(v.lower())
            res.append(v)
    return res


def km(a: tuple[float, float], b: tuple[float, float]) -> float:
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def main() -> int:
    redo = "--all" in sys.argv
    approx_only = "--approx" in sys.argv
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    out: dict[str, dict] = {}
    cities: dict[tuple[str, str], tuple[float, float] | None] = {}
    for h in HOUSES:
        hid = h["id"]
        if hid in HAND:
            out[hid] = {"lat": HAND[hid][0], "lon": HAND[hid][1]}
            continue
        if hid in old and not redo and not (approx_only and old[hid].get("approx")):
            out[hid] = old[hid]
            continue
        ck = (h["city"], h["country"])
        if ck not in cities:
            cities[ck] = search(h["city"], h["country"])
        city = cities[ck]
        hit = None
        for name in variants(h["name"]):
            hit = search(f"{name}, {h['city']}", h["country"])
            if hit and city and km(hit, city) > MAX_KM:
                print(f"  {hid}: träffen för {name!r} ligger {km(hit, city):.0f} km från {h['city']}")
                hit = None
            if hit:
                break
        if hit:
            out[hid] = {"lat": round(hit[0], 5), "lon": round(hit[1], 5)}
        elif city:
            out[hid] = {"lat": round(city[0], 5), "lon": round(city[1], 5), "approx": True}
        else:
            print(f"  {hid}: hittades inte")
            continue
        print(f"{hid:<32} {out[hid]}")
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    exact = sum(1 for v in out.values() if not v.get("approx"))
    print(f"{len(out)} av {len(HOUSES)} hus: {exact} på huset, {len(out) - exact} på orten -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
