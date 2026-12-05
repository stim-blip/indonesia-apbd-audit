"""Reproducible nationwide audit of all 38 Indonesian provincial budgets (APBD 2024) via civicmetric."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import median

from civicmetric import (
    PolicyProgram,
    compute_composite_index,
    djpk_lines_to_transactions,
    evaluate_fiscal_audit,
    evaluate_policies,
    load_djpk_apbd,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MANIFEST = BASE_DIR / "provinces.json"
OUT_MD = BASE_DIR / "RESULTS_2024.md"
OUT_JSON = BASE_DIR / "summary_2024.json"


def _find_line(lines, account_name: str):
    target = account_name.strip().lower()
    for line in lines:
        if line.account.strip().lower() == target:
            return line
    return None


def main() -> int:
    provinces = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rows_summary: list[dict] = []

    for p in provinces:
        code = p["code"]
        name = p["name"]
        xls_path = DATA_DIR / p["file"]
        source_url = (
            f"https://djpk.kemenkeu.go.id/portal/csv_apbd?type=apbd&periode=12&tahun=2024&provinsi={code}&pemda=--"
        )
        lines = load_djpk_apbd(xls_path)
        txs = djpk_lines_to_transactions(lines, region=name, source_url=source_url)
        fiscal_mod = evaluate_fiscal_audit(txs, data_granularity="aggregate")

        pendapatan = _find_line(lines, "Pendapatan Daerah")
        pad = _find_line(lines, "PAD")
        belanja = _find_line(lines, "Belanja Daerah")
        pegawai = _find_line(lines, "Belanja Pegawai")
        modal = _find_line(lines, "Belanja Modal")

        pad_ratio = (
            (pad.budget_realized / pendapatan.budget_realized * 100.0)
            if (pad and pendapatan and pendapatan.budget_realized > 0)
            else 0.0
        )
        modal_share = (
            (modal.budget_realized / belanja.budget_realized * 100.0)
            if (modal and belanja and belanja.budget_realized > 0)
            else 0.0
        )
        pegawai_share = (
            (pegawai.budget_realized / belanja.budget_realized * 100.0)
            if (pegawai and belanja and belanja.budget_realized > 0)
            else 0.0
        )
        absorption_pct = belanja.realization_pct if belanja else 0.0

        prog = PolicyProgram(
            program_id=f"APBD-{code}-2024",
            name=f"{name} APBD Expenditure Realization",
            institution=name,
            budget_allocated=belanja.budget_allocated if belanja else 0.0,
            budget_realized=belanja.budget_realized if belanja else 0.0,
            target_metric=100.0,
            actual_metric=absorption_pct,
            metric_type="administrative_output",
            source_url=source_url,
        )
        policy_mod = evaluate_policies([prog])
        comp = compute_composite_index(name, [fiscal_mod, policy_mod])

        rows_summary.append(
            {
                "code": code,
                "name": name,
                "belanja_trillion": round((belanja.budget_realized / 1e12), 2) if belanja else 0.0,
                "absorption_pct": round(absorption_pct, 2),
                "pad_ratio": round(pad_ratio, 2),
                "modal_share": round(modal_share, 2),
                "pegawai_share": round(pegawai_share, 2),
                "fiscal_score": fiscal_mod.score,
                "composite_score": comp.composite_score,
                "outliers": len(fiscal_mod.details.get("outliers", [])),
            }
        )

    total_trillion = sum(r["belanja_trillion"] for r in rows_summary)
    med_pad = median(r["pad_ratio"] for r in rows_summary)
    med_modal = median(r["modal_share"] for r in rows_summary)
    med_pegawai = median(r["pegawai_share"] for r in rows_summary)
    pegawai_gt_modal = sum(1 for r in rows_summary if r["pegawai_share"] > r["modal_share"])

    OUT_JSON.write_text(
        json.dumps(
            {
                "fiscal_year": 2024,
                "provinces_audited": len(rows_summary),
                "total_realized_spend_idr_trillion": round(total_trillion, 2),
                "median_pad_independence_pct": round(med_pad, 2),
                "median_capital_spend_pct": round(med_modal, 2),
                "median_personnel_spend_pct": round(med_pegawai, 2),
                "provinces_personnel_exceeds_capital": pegawai_gt_modal,
                "provinces": rows_summary,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    md_lines = [
        f"# Nationwide Empirical Audit: All {len(rows_summary)} Indonesian Provincial Budgets (APBD 2024)",
        "",
        f"Generated reproducibly via [`civicmetric`](https://pypi.org/project/civicmetric/) from official Ministry of Finance (DJPK Kemenkeu) SpreadsheetML `.xls` exports.",
        "",
        "## Nationwide Summary",
        "",
        f"- **Provinces Audited:** `{len(rows_summary)} / 38` (100% national coverage)",
        f"- **Total Realized Regional Spending:** **`IDR {total_trillion:,.2f} Trillion`**",
        f"- **Median Fiscal Independence (`PAD %`):** `{med_pad:.1f}%`",
        f"- **Median Personnel Spend (`Belanja Pegawai`):** `{med_pegawai:.1f}%` vs **Median Capital Spend (`Belanja Modal`):** `{med_modal:.1f}%`",
        f"- **Provinces Spending More on Civil-Service Salaries than Capital Infrastructure:** `{pegawai_gt_modal} / {len(rows_summary)}`",
        "",
        "## Full 38-Province Breakdown (Sorted by Fiscal Independence `PAD %`)",
        "",
        "| Code | Province | Realized Spend (IDR T) | Absorption (%) | Fiscal Independence (`PAD %`) | Capital (`Modal %`) | Personnel (`Pegawai %`) | Outliers | `civicmetric` Score |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for r in sorted(rows_summary, key=lambda x: x["pad_ratio"], reverse=True):
        md_lines.append(
            f"| `{r['code']}` | **{r['name']}** | {r['belanja_trillion']:.2f} T | "
            f"{r['absorption_pct']:.1f}% | {r['pad_ratio']:.1f}% | "
            f"{r['modal_share']:.1f}% | {r['pegawai_share']:.1f}% | "
            f"{r['outliers']} | **{r['composite_score']:.2f}** |"
        )

    md_lines.extend(
        [
            "",
            "> **Source:** Official DJPK Kementerian Keuangan RI APBD Portal (`https://djpk.kemenkeu.go.id/portal/data/apbd`), Period 12, Fiscal Year 2024.",
        ]
    )

    OUT_MD.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD} and {OUT_JSON} ({len(rows_summary)} provinces, IDR {total_trillion:,.2f}T).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
