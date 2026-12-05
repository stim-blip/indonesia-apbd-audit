# Indonesia Nationwide Provincial Budget Audit (All 38 Provinces, APBD 2024)

[![Verify APBD Audit](https://github.com/xlixzolit/indonesia-apbd-audit/actions/workflows/audit-ci.yml/badge.svg)](https://github.com/xlixzolit/indonesia-apbd-audit/actions/workflows/audit-ci.yml)
[![Powered by civicmetric](https://img.shields.io/pypi/v/civicmetric.svg?label=civicmetric)](https://pypi.org/project/civicmetric/)

Reproducible nationwide empirical audit of **IDR 1,365.10 Trillion** (~$85B USD) in realized 2024 regional government spending across **all 38 Indonesian provinces**, parsed directly from official Ministry of Finance (**DJPK Kemenkeu**) SpreadsheetML `.xls` exports using [`civicmetric`](https://github.com/xlixzolit/civicmetric).

---

## Nationwide Headline Findings (FY 2024)

- **Coverage:** `38 / 38` Indonesian provinces (100% national coverage)
- **Total Realized Regional Spending:** **`IDR 1,365.10 Trillion`**
- **Median Fiscal Independence (`PAD / Pendapatan Daerah`):** **`18.3%`** (heavy reliance on central transfers outside economic hubs)
- **Median Personnel Spend (`Belanja Pegawai`):** **`34.9%`** vs **Median Capital Spend (`Belanja Modal`):** **`14.9%`**
- **Structural Imbalance (FY 2024):** **`32 / 38` provinces (84.2%)** spent more on routine civil-service personnel than on productive capital infrastructure.

## Multi-Year Shift (2023 → 2024, All 38 Provinces)

- **Total Realized Spend:** `IDR 1,193.23 Trillion` (2023) → **`IDR 1,365.10 Trillion`** (2024)
- **Median Personnel Spend Growth (`Belanja Pegawai` YoY):** **`+23.4%`**
- **Median Capital Spend Growth (`Belanja Modal` YoY):** **`-3.9%`**
- **Crowding-Out Signal:** **`23 / 38` provinces (60.5%)** expanded civil-service personnel spending while shrinking capital infrastructure investment.

See [RESULTS_2024.md](RESULTS_2024.md), [RESULTS_YOY_2023_2024.md](RESULTS_YOY_2023_2024.md), and the JSON summaries ([summary_2024.json](summary_2024.json), [summary_yoy_2023_2024.json](summary_yoy_2023_2024.json)).

---

## Reproduce Locally

```bash
pip install -r requirements.txt
python run_audit.py
python run_yoy_audit.py
```

## Data Provenance

All 38 `.xls` files in [`data/`](data/) are unmodified official SpreadsheetML exports retrieved from the Directorate General of Fiscal Balance, Ministry of Finance of the Republic of Indonesia (`https://djpk.kemenkeu.go.id/portal/data/apbd`, Period 12, Fiscal Year 2024).

## License

MIT License — see [LICENSE](LICENSE).
