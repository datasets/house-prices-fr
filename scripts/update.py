"""Rebuild data/paris.csv from Jacques Friggit's long-run series at the IGEDD (French environment ministry).

1201-1839: "Indices du prix de l'immobilier d'habitation à Paris depuis 1200", a closed file, in constant money.
1840 on:   "Séries longues de valeurs annuelles depuis 1800", found from the IGEDD page because its address changes
           with each edition. It gives prices in current money; the constant-money figure divides by its price index.
"""
import io
import re
import time
from pathlib import Path

import pandas as pd
import requests

SITE = "https://www.igedd.developpement-durable.gouv.fr/"
PAGE = SITE + "prix-immobilier-evolution-a-long-terme-a1048.html"
HEADERS = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}


def get(url):
    time.sleep(1)  # the site asks for one second between requests
    response = requests.get(url, headers=HEADERS, timeout=60)
    response.raise_for_status()
    return response


def early_series(binary):
    """Constant-money index, 2000 = 1: d'Avenel to 1789, then Duon (centre of Paris) to 1839."""
    sheet = pd.read_excel(io.BytesIO(binary), sheet_name="Données - data", header=None)
    series = {}
    for _, row in sheet.iloc[4:].iterrows():
        year = pd.to_numeric(row[0], errors="coerce")
        if pd.isna(year) or year >= 1840 or int(year) in series:
            continue
        value = pd.to_numeric(row[2] if year <= 1789 else row[3], errors="coerce")
        if pd.notna(value):
            series[int(year)] = float(value)
    return series


def modern_series(binary):
    """Two rows of the long-run workbook, by year: Paris home prices and consumer prices (2000 = 1)."""
    sheet = pd.read_excel(io.BytesIO(binary), sheet_name="Series", header=None)
    label = sheet[0].astype(str).str.strip()
    years = pd.to_numeric(sheet.iloc[label[label == "Série"].index[0], 3:], errors="coerce")

    def row(name):
        values = pd.to_numeric(sheet.iloc[label[label == name].index[0], 3:], errors="coerce")
        return {int(y): float(v) for y, v in zip(years, values) if pd.notna(y) and pd.notna(v)}

    return row("Indice du prix des logements, Paris (€, base 2000)"), row("Indice des prix à la consommation (€, base 2000)")


def main():
    links = re.findall(r'href=["\']([^"\']*IMG/xls/[^"\']+\.xlsx?)', get(PAGE).text)
    early_link = next(x for x in links if "prix-immo-paris-1200" in x)
    modern_link = next(x for x in links if "valeur-immobilier-depuis-1800" in x)
    early = early_series(get(requests.compat.urljoin(SITE, early_link)).content)
    nominal, consumer = modern_series(get(requests.compat.urljoin(SITE, modern_link)).content)

    rows = [(year, value, value) for year, value in early.items()]
    rows += [(year, value, value / consumer[year]) for year, value in nominal.items() if year >= 1840]
    rows.sort()
    years = [r[0] for r in rows]
    assert years == list(range(1201, years[-1] + 1)) and years[-1] >= 2025, (years[0], years[-1], len(years))
    table = pd.DataFrame(rows, columns=["year", "price index", "real price index"])
    table.to_csv(Path(__file__).resolve().parents[1] / "data" / "paris.csv", index=False)
    print(f"{len(rows)} years, {years[0]} to {years[-1]}")


if __name__ == "__main__":
    main()
