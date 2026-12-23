"""Build prison population by European country and year from Eurostat.

Sources: Eurostat tables crim_pris_age (prisoners by age and sex), crim_pris_cap (capacity), crim_pris_tri (legal status),
crim_pris_pop (prison population 1993-2007, not comparable) and demo_pjan (population of the EU, for the EU rate).
Writes data/prisoners.csv, data/prisoners-1993-2007.csv and data/eu-total.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data"
END = ["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"]
START = ["DATAFLOW", "LAST UPDATE", "freq"]

# Eurostat's copyright notice does not allow commercial reuse of data for countries outside the EU, EFTA and the
# official candidates, so only those three groups are kept. Status checked 23 December 2026. Add a country here when
# it becomes a candidate; take one out if it loses that status.
EU = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "HR": "Croatia", "CY": "Cyprus", "CZ": "Czechia",
      "DK": "Denmark", "EE": "Estonia", "FI": "Finland", "FR": "France", "DE": "Germany", "EL": "Greece",
      "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LV": "Latvia", "LT": "Lithuania", "LU": "Luxembourg",
      "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SK": "Slovakia",
      "SI": "Slovenia", "ES": "Spain", "SE": "Sweden"}
EFTA = {"IS": "Iceland", "LI": "Liechtenstein", "NO": "Norway", "CH": "Switzerland"}
CANDIDATES = {"AL": "Albania", "BA": "Bosnia and Herzegovina", "GE": "Georgia", "MD": "Moldova", "ME": "Montenegro",
              "MK": "North Macedonia", "RS": "Serbia", "TR": "Türkiye", "UA": "Ukraine"}
COUNTRIES = {**EU, **EFTA, **CANDIDATES}


def fetch(table, dims, key="", keep=COUNTRIES):
    """{(geo, year, dim values...): number} for the countries kept."""
    req = urllib.request.Request(f"{API}/{table}{key}?format=SDMX-CSV", headers={"User-Agent": "DataHub (datahub.io)"})
    with urllib.request.urlopen(req, timeout=180) as r:
        reader = csv.DictReader(io.StringIO(r.read().decode("utf-8")))
    assert reader.fieldnames == START + dims + END, (table, reader.fieldnames)
    out = {}
    for r in reader:
        if r["geo"] in keep and r["OBS_VALUE"]:
            k = (r["geo"], int(r["TIME_PERIOD"]), *(r[d] for d in dims))
            assert r["freq"] == "A" and k not in out, r
            out[k] = float(r["OBS_VALUE"])
            assert out[k] >= 0, r
    assert out, table
    return out


def whole(v):
    assert v is None or v == int(v), v
    return "" if v is None else int(v)


def share(part, total):
    return "" if part is None or not total else round(100 * part / total, 1)


def countries():
    people = fetch("crim_pris_age", ["age", "sex", "unit"])
    places = fetch("crim_pris_cap", ["indic_cr", "unit"])
    status = fetch("crim_pris_tri", ["leg_stat", "unit"])
    out, adjusted = [], []
    for geo, y in sorted({k[:2] for k in people}, key=lambda k: (COUNTRIES[k[0]], k[1])):
        n = people.get((geo, y, "TOTAL", "T", "NR"))
        if n is None:
            continue
        women, adult, young = (people.get((geo, y, a, "F", "NR")) for a in ("TOTAL", "ADULT", "JUVENILE"))
        # Eurostat's total leaves out girls in many years to 2012, and holds girls only for Portugal in 2016-2018
        if women is not None and adult is not None and young and women < adult + young:
            women = adult + young
            adjusted.append((geo, y))
        held, capacity = places.get((geo, y, "PRIS_ACT_CAP", "NR")), places.get((geo, y, "PRIS_OFF_CAP", "NR"))
        before, sentenced = status.get((geo, y, "TRI_PRE", "NR")), status.get((geo, y, "TRI_SPSD", "NR"))
        assert held is None or abs(held / n - 1) < 0.05, (geo, y, n, held)
        assert women is None or women < 0.2 * n, (geo, y, women, n)
        assert before is None or before <= n, (geo, y, before, n)
        before_share = "" if sentenced is None else share(before, (before or 0) + sentenced)
        # Eurostat publishes this share for EU countries only. Its figure for Spain in 2021-2023 predates a revision of the counts.
        official = status.get((geo, y, "TRI_PRE", "PC"))
        assert official is None or before_share == "" or abs(before_share - official) < 2, (geo, y, before_share, official)
        rate = people.get((geo, y, "TOTAL", "T", "P_HTHAB"))
        out.append({"country_code": geo, "country": COUNTRIES[geo], "year": y, "prisoners": whole(n),
                    "prisoners_per_100000": "" if rate is None else round(rate, 2),
                    "women": whole(women), "women_share": share(women, n),
                    "held_before_trial": whole(before), "held_before_trial_share": before_share,
                    "official_capacity": whole(capacity), "occupancy_rate": share(held, capacity)})
    print(f"girls or adult women added to the women's total in {len(adjusted)} country-years: "
          + ", ".join(sorted({str(y) for _, y in adjusted})))
    return out


def eu_total(rows):
    """Sum of the 27 members. A missing country takes its last available figure, as in Eurostat's own EU totals."""
    pop = {k[1]: v for k, v in fetch("demo_pjan", ["unit", "age", "sex"], "/A.NR.TOTAL.T.EU27_2020", {"EU27_2020"}).items()}
    n = {(r["country_code"], r["year"]): r["prisoners"] for r in rows if r["country_code"] in EU}
    out = []
    for y in sorted({y for _, y in n}):
        total, filled = 0, []
        for geo in EU:
            last = max((z for g, z in n if g == geo and z <= y), default=None)
            assert last is not None and y - last <= 2, (geo, y)
            total += n[geo, last]
            if last < y:
                filled.append(EU[geo])
        if len(filled) > 3:  # too few countries have reported this year
            continue
        out.append({"year": y, "prisoners": total, "prisoners_per_100000": round(1e5 * total / pop[y], 2),
                    "carried_forward": "; ".join(sorted(filled))})
    return out


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")


def main():
    now = countries()
    old = [{"country_code": g, "country": COUNTRIES[g], "year": y, "prisoners": whole(v)}
           for (g, y, _), v in sorted(fetch("crim_pris_pop", ["unit"]).items(), key=lambda kv: (COUNTRIES[kv[0][0]], kv[0][1]))]
    eu = eu_total(now)
    assert min(r["year"] for r in now) == 2008 and max(r["year"] for r in now) >= 2024
    assert len(now) >= 600 and len({r["country"] for r in now}) >= 37, len(now)
    assert len(old) >= 480 and (min(r["year"] for r in old), max(r["year"] for r in old)) == (1993, 2007), len(old)
    assert len(eu) >= 17 and all(400000 < r["prisoners"] < 650000 for r in eu)
    write("prisoners.csv", now)
    write("prisoners-1993-2007.csv", old)
    write("eu-total.csv", eu)


if __name__ == "__main__":
    main()
