"""Reproducible 2023 vs 2024 Year-over-Year (YoY) fiscal audit across all 38 Indonesian provinces."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import median

from civicmetric import load_djpk_apbd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MANIFEST = BASE_DIR / "provinces.json"
OUT_MD = BASE_DIR / "RESULTS_YOY_2023_2024.md"
OUT_JSON = BASE_DIR / "summary_yoy_2023_2024.json"


def _find(lines, account: str) -> float:
    target = account.strip().lower()
    for line in lines:
        if line.account.strip().lower() == target:
            return line.budget_realized
    return 0.0


def _pct_change(prev: float, curr: float) -> float | None:
    if prev <= 0:
        return None
    return (curr - prev) / prev * 100.0


def main() -> int:
    provinces = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rows: list[dict] = []

    for p in provinces:
        code = p["code"]
        name = p["name"]
        f24 = DATA_DIR / p["file"]
        f23 = DATA_DIR / p["file"].replace("apbd_2024_", "apbd_2023_")
        if not f23.exists() or not f24.exists():
            continue

        l23 = load_djpk_apbd(f23)
        l24 = load_djpk_apbd(f24)

        b23, b24 = _find(l23, "Belanja Daerah"), _find(l24, "Belanja Daerah")
        pad23, pad24 = _find(l23, "PAD"), _find(l24, "PAD")
        peg23, peg24 = _find(l23, "Belanja Pegawai"), _find(l24, "Belanja Pegawai")
        mod23, mod24 = _find(l23, "Belanja Modal"), _find(l24, "Belanja Modal")

        if b23 <= 0 or b24 <= 0:
            continue

        rows.append(
            {
                "code": code,
                "name": name,
                "spend_2023_t": round(b23 / 1e12, 2),
                "spend_2024_t": round(b24 / 1e12, 2),
                "spend_yoy_pct": round(_pct_change(b23, b24) or 0.0, 2),
                "pad_yoy_pct": round(_pct_change(pad23, pad24) or 0.0, 2),
                "pegawai_yoy_pct": round(_pct_change(peg23, peg24) or 0.0, 2),
                "modal_yoy_pct": round(_pct_change(mod23, mod24) or 0.0, 2),
            }
        )

    tot23 = sum(r["spend_2023_t"] for r in rows)
    tot24 = sum(r["spend_2024_t"] for r in rows)
    med_peg_yoy = median(r["pegawai_yoy_pct"] for r in rows) if rows else 0.0
    med_mod_yoy = median(r["modal_yoy_pct"] for r in rows) if rows else 0.0
    modal_declined = sum(1 for r in rows if r["modal_yoy_pct"] < 0)
    pegawai_up_modal_down = sum(
        1 for r in rows if r["pegawai_yoy_pct"] > 0 and r["modal_yoy_pct"] < 0
    )

    OUT_JSON.write_text(
        json.dumps(
            {
                "provinces_compared": len(rows),
                "total_spend_2023_idr_trillion": round(tot23, 2),
                "total_spend_2024_idr_trillion": round(tot24, 2),
                "median_personnel_yoy_pct": round(med_peg_yoy, 2),
                "median_capital_yoy_pct": round(med_mod_yoy, 2),
                "provinces_capital_spend_declined": modal_declined,
                "provinces_personnel_up_capital_down": pegawai_up_modal_down,
                "provinces": rows,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    md = [
        f"# Multi-Year YoY Audit: Indonesian Provincial Budgets (2023 vs 2024, {len(rows)} Provinces)",
        "",
        "Generated reproducibly via [`civicmetric`](https://pypi.org/project/civicmetric/) (`v0.3.0`) from official DJPK Kemenkeu Period 12 APBD exports.",
        "",
        "## Nationwide YoY Shift (2023 → 2024)",
        "",
        f"- **Provinces Compared:** `{len(rows)} / 38`",
        f"- **Total Realized Regional Spending:** `IDR {tot23:,.2f}T` (2023) → **`IDR {tot24:,.2f}T`** (2024)",
        f"- **Median Personnel Spend Growth (`Belanja Pegawai` YoY):** `{med_peg_yoy:+.1f}%`",
        f"- **Median Capital Spend Growth (`Belanja Modal` YoY):** `{med_mod_yoy:+.1f}%`",
        f"- **Provinces Where Capital Infrastructure Spend Declined:** `{modal_declined} / {len(rows)}`",
        f"- **Provinces Where Personnel Spend Grew While Capital Spend Shrank:** **`{pegawai_up_modal_down} / {len(rows)}`**",
        "",
        "## Full Province-by-Province YoY Table (Sorted by Capital Spend Change)",
        "",
        "| Code | Province | Spend 2023 (T) | Spend 2024 (T) | Spend YoY | PAD YoY | Personnel (`Pegawai`) YoY | Capital (`Modal`) YoY |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]

    for r in sorted(rows, key=lambda x: x["modal_yoy_pct"]):
        md.append(
            f"| `{r['code']}` | **{r['name']}** | {r['spend_2023_t']:.2f} T | {r['spend_2024_t']:.2f} T | "
            f"{r['spend_yoy_pct']:+.1f}% | {r['pad_yoy_pct']:+.1f}% | "
            f"{r['pegawai_yoy_pct']:+.1f}% | **{r['modal_yoy_pct']:+.1f}%** |"
        )

    md.extend(
        [
            "",
            "> **Source:** Official DJPK Kementerian Keuangan RI APBD Portal (`https://djpk.kemenkeu.go.id/portal/data/apbd`), Period 12, FY 2023 & FY 2024.",
        ]
    )

    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD} ({len(rows)} provinces compared, 2023={tot23:.2f}T -> 2024={tot24:.2f}T).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
