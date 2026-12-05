# Empirical Audit: 2024 Indonesian Provincial Budgets (DJPK Kemenkeu APBD)

Generated reproducibly via [`civicmetric`](https://pypi.org/project/civicmetric/) (`v0.2.0`) from official Ministry of Finance (DJPK Kemenkeu) SpreadsheetML `.xls` exports.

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

## Key Structural Takeaways

1. **Personnel vs. Capital Expenditure Imbalance:** Across several provinces, routine civil-service personnel spending (*Belanja Pegawai*) consumes 25–38% of total regional spending, exceeding productive capital infrastructure investment (*Belanja Modal*).
2. **Fiscal Transfer Dependency:** Outside major economic hubs (DKI Jakarta, West/Central/East Java), regional budgets remain heavily reliant on central government transfers (*TKDD*) rather than local own-source revenue (*PAD*).
3. **Goodhart's Law Guard Active:** High administrative absorption (>90%) is capped at `80.0` in `civicmetric.policy` unless paired with independent welfare outcome gains (e.g., BPS poverty/infrastructure improvements).

> **Source:** Official DJPK Kementerian Keuangan RI APBD Portal (`https://djpk.kemenkeu.go.id/portal/data/apbd`), Period 12, Fiscal Year 2024.
