#!/usr/bin/env python3
"""Verify the 180-record r2SCAN audit table; --live rechecks gaps against MP OPTIMADE."""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "data", "audit_results_180.csv"), encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
gaps = [float(r["r2scan_hull"]) for r in rows]
res = [r for r in rows if r["status"] == "residual_above_0.05"]
neg = [r for r in rows if r["status"] == "byproduct_more_stable"]
print(f"records={len(rows)}  <=0.05={sum(g <= 0.05 for g in gaps)}  >0.05={sum(g > 0.05 for g in gaps)}  negative={len(neg)}")
print("residual >0.05 eV/atom:")
for r in sorted(res, key=lambda r: -float(r["r2scan_hull"])):
    print(f"  {r['target']:>7s} -> {r['byproduct']:<7s}  {r['mp_id']:<21s}  "
          f"legacy={float(r['legacy_gga_hull']):.6f}  r2scan={float(r['r2scan_hull']):.6f}  {r['recipe_doi']}")
expected = {("MnB", "Mn2B"), ("Mg2Si", "Mg9Si5"), ("CrB", "Cr2B"), ("Cr2AlC", "Cr2Al"),
            ("TiCoSb", "CoSb"), ("CrSi2", "Cr5Si3"), ("Mn3B4", "MnB2"), ("CoTi", "Co2Ti")}
assert len(rows) == 180 and sum(g <= 0.05 for g in gaps) == 172 and len(neg) == 11 and len(res) == 8
assert {(r["target"], r["byproduct"]) for r in res} == expected
if "--live" in sys.argv:
    import requests
    ids = sorted({i for r in rows for i in r["mp_id"].split("|")})
    cache = {}
    for k in range(0, len(ids), 40):
        flt = " OR ".join(f'id="{i}"' for i in ids[k:k + 40])
        url = "https://optimade.materialsproject.org/v1/structures"
        params = {"filter": flt, "page_limit": 100, "response_fields": "_mp_stability"}
        response = requests.get(url, params=params, timeout=60)
        response.raise_for_status()
        for x in response.json()["data"]:
            cache[x["id"]] = x["attributes"]["_mp_stability"]["r2scan"]["energy_above_hull"]
    worst = 0.0
    for r in rows:
        target, *byproducts = [cache[i] for i in r["mp_id"].split("|")]
        worst = max(worst, abs((min(byproducts) - target) - float(r["r2scan_hull"])))
    assert len(cache) == len(ids) and worst < 1e-5, (len(cache), len(ids), worst)
    print(f"live MP OPTIMADE recheck passed: {len(ids)} MP IDs, {len(rows)} records, max abs diff {worst:.1e} eV/atom")
print("OK")
