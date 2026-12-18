"""Build beneficiaries of temporary protection in Europe (Eurostat migr_asytpsm).

Fetches three Eurostat API queries (JSON-stat), keeps them in archive/, and writes:
  data/monthly.csv  people under temporary protection at the end of each month, by host
                    country: Ukrainian citizens and all citizenships
  data/latest.csv   each host country's latest month, Ukrainians, population on 1 January
                    (demo_pjan) and Ukrainians per 1,000 residents

Standard library only. Run: python3 scripts/build.py [--offline]
"""
import csv
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
QUERIES = {
    "tp-ukrainians.json": "migr_asytpsm?format=JSON&lang=EN&sex=T&age=TOTAL&citizen=UA",
    "tp-all-citizenships.json": "migr_asytpsm?format=JSON&lang=EN&sex=T&age=TOTAL&citizen=TOTAL",
    "population.json": "demo_pjan?format=JSON&lang=EN&sex=T&age=TOTAL&sinceTimePeriod=2024",
}


def fetch():
    for name, q in QUERIES.items():
        req = urllib.request.Request(API + q, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
        d = json.loads(body)
        assert "value" in d and d["value"], f"{name}: no values"
        (ROOT / "archive" / name).write_bytes(body)


def load(name):
    d = json.loads((ROOT / "archive" / name).read_text())
    dims, size = d["id"], d["size"]
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda x: x[1]) for k in dims}
    out = {}
    for idx, v in d["value"].items():
        i, key = int(idx), {}
        for k, s in zip(reversed(dims), reversed(size)):
            key[k] = cats[k][i % s][0]
            i //= s
        out[(key["geo"], key["time"])] = v
    return d, out


def main():
    if "--offline" not in sys.argv:
        fetch()
    d, ua = load("tp-ukrainians.json")
    _, tot = load("tp-all-citizenships.json")
    _, pop = load("population.json")
    labels = d["dimension"]["geo"]["category"]["label"]
    labels = {g: ("European Union (27)" if g == "EU27_2020" else n) for g, n in labels.items()}
    order = [g for g, _ in sorted(d["dimension"]["geo"]["category"]["index"].items(), key=lambda x: x[1])]
    keys = sorted(set(ua) | set(tot), key=lambda k: (k[1], order.index(k[0])))
    assert len(keys) > 1400, len(keys)
    monthly = [[t, g, labels[g], int(ua[(g, t)]) if (g, t) in ua else "", int(tot[(g, t)]) if (g, t) in tot else ""] for g, t in keys]
    latest = []
    for g in order:
        ts = sorted(t for gg, t in ua if gg == g)
        if not ts:
            continue
        t = ts[-1]
        py = max((y for gg, y in pop if gg == g), default=None)
        p = int(pop[(g, py)]) if py else ""
        latest.append([g, labels[g], t, int(ua[(g, t)]), py or "", p, f"{ua[(g, t)] / p * 1000:.1f}" if p else ""])
    for name, head, rows in [
        ("monthly.csv", ["month", "geo", "country", "ukrainians", "all_citizenships"], monthly),
        ("latest.csv", ["geo", "country", "month", "ukrainians", "population_year", "population", "ukrainians_per_1000"], latest),
    ]:
        with open(ROOT / "data" / name, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
    print(f"{len(monthly)} monthly rows to {max(t for _, t in keys)}; {len(latest)} countries; Eurostat updated {d.get('updated')}")


if __name__ == "__main__":
    main()
