# Indonesia Provincial Budget Audit (APBD 2024)

[![Verify APBD Audit](https://github.com/xlixzolit/indonesia-apbd-audit/actions/workflows/audit-ci.yml/badge.svg)](https://github.com/xlixzolit/indonesia-apbd-audit/actions/workflows/audit-ci.yml)
[![Powered by civicmetric](https://img.shields.io/pypi/v/civicmetric.svg?label=civicmetric)](https://pypi.org/project/civicmetric/)

Reproducible empirical audit of **IDR 671.14 Trillion** in realized 2024 regional government spending across 8 major Indonesian provinces, parsed directly from official Ministry of Finance (**DJPK Kemenkeu**) SpreadsheetML `.xls` exports using [`civicmetric`](https://github.com/xlixzolit/civicmetric).

---

## Summary Findings (FY 2024)

| Code | Province | Realized Spend (IDR Trillion) | Absorption (%) | Fiscal Independence (`PAD %`) | Capital Spend (`Modal %`) | Personnel Spend (`Pegawai %`) | Outliers | `civicmetric` Score |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `09` | **DKI Jakarta** | 70.01 T | 96.4% | 69.6% | 15.7% | 27.4% | 1 | **88.97** |
| `10` | **West Java** | 143.62 T | 96.9% | 38.3% | 11.5% | 32.6% | 4 | **82.67** |
| `13` | **East Java** | 142.47 T | 93.8% | 35.1% | 11.8% | 32.3% | 5 | **80.70** |
| `12` | **DI Yogyakarta** | 17.55 T | 97.2% | 32.6% | 10.6% | 36.0% | 4 | **80.45** |
| `11` | **Central Java** | 116.04 T | 96.8% | 32.3% | 10.0% | 36.9% | 4 | **82.17** |
| `02` | **North Sumatra** | 62.73 T | 92.9% | 23.4% | 15.1% | 35.3% | 4 | **80.86** |
| `17` | **East Kalimantan** | 78.00 T | 93.5% | 21.0% | 37.3% | 17.2% | 4 | **80.86** |
| `01` | **Aceh** | 40.72 T | 96.2% | 15.4% | 10.5% | 35.3% | 4 | **81.23** |

See [RESULTS_2024.md](RESULTS_2024.md) for structural takeaways and methodology notes.

---

## Reproduce Locally

```bash
pip install -r requirements.txt
python run_audit.py
```

## Data Provenance

Raw `.xls` files in [`data/`](data/) are unmodified official SpreadsheetML exports retrieved from the Directorate General of Fiscal Balance, Ministry of Finance of the Republic of Indonesia (`https://djpk.kemenkeu.go.id/portal/data/apbd`, Period 12, Fiscal Year 2024).

## License

MIT License — see [LICENSE](LICENSE).
