import io
from pathlib import Path

import pandas as pd
import requests


LEGACY_URL = "https://www.igedd.developpement-durable.gouv.fr/IMG/xls/prix-immo-paris-1200-2012_cle2f2d1a.xls"
MODERN_URL = "https://www.igedd.developpement-durable.gouv.fr/IMG/xls/valeur-immobilier-1800-2020_cle2abd1f.xls"


def get_excel(url: str) -> bytes:
    resp = requests.get(url, timeout=60)
    resp.raise_for_status()
    ctype = (resp.headers.get("Content-Type") or "").lower()
    if "excel" not in ctype and "sheet" not in ctype:
        raise ValueError(f"unexpected content-type for {url}: {ctype}")
    return resp.content


def build_legacy_series(binary: bytes) -> pd.DataFrame:
    df = pd.read_excel(io.BytesIO(binary), sheet_name="Données - data", skiprows=3)
    df = df.rename(
        columns={
            "Year": "year",
            "D'Avenel 1200-1789": "davenel",
            "Duon 1790-1840 center of Paris before adjustment for aging": "duon",
            "1840-2012 after Duon's adjustment for aging": "adjusted",
        }
    )
    series = []
    for _, row in df.iterrows():
        year = row.get("year")
        if pd.isna(year):
            continue
        try:
            y = int(float(year))
        except (TypeError, ValueError):
            continue
        value = None
        if y <= 1789:
            value = row.get("davenel")
        elif y <= 1839:
            value = row.get("duon")
        else:
            value = row.get("adjusted")
        try:
            if pd.notna(value):
                series.append((y, float(value)))
        except (TypeError, ValueError):
            continue
    return pd.DataFrame(series, columns=["year", "price index"])


def build_modern_series(binary: bytes) -> pd.DataFrame:
    raw = pd.read_excel(io.BytesIO(binary), sheet_name="Series", header=None)
    header_idx = None
    row_idx = None
    for i in range(len(raw)):
        v = str(raw.iloc[i, 0])
        if v == "Série":
            header_idx = i
        if "Indice du prix des logements, Paris" in v:
            row_idx = i
            break
    if header_idx is None or row_idx is None:
        return pd.DataFrame(columns=["year", "price index"])

    years = raw.iloc[header_idx, 3:]
    values = raw.iloc[row_idx, 3:]
    series = []
    for y, v in zip(years, values):
        if pd.notna(y) and pd.notna(v):
            year = int(float(y))
            series.append((year, float(v)))
    return pd.DataFrame(series, columns=["year", "price index"])


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    legacy = build_legacy_series(get_excel(LEGACY_URL))
    modern = build_modern_series(get_excel(MODERN_URL))
    merged = pd.concat([legacy, modern], ignore_index=True)
    # Stable sort so the modern series (concatenated last) always wins on overlapping years.
    merged = merged.sort_values("year", kind="stable").drop_duplicates(subset=["year"], keep="last")
    merged.to_csv(data_dir / "paris.csv", index=False)


if __name__ == "__main__":
    main()
