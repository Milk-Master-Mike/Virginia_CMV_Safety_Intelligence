# Virginia CMV Safety Intelligence
Independent portfolio prototype, not an official VSP product.

Open `index.html` in a browser. No installation or network required for dashboard interactions. The embedded CSV matches `data.csv` and is a frozen source snapshot. Year range, metric selection, CSV export and reconciliation are implemented.

## Source and definitions
FMCSA A&I Virginia large-truck summary, calendar years 2021–2025, MCMIS snapshot October 30, 2026 (rendered report): https://ai.fmcsa.dot.gov/CrashStatistics/ . Values transcribed from the rendered report, which was more recent than the separately indexed text version (September 25, 2026). Do not mix snapshots. FMCSA considers MCMIS data preliminary for 22 months. 2025 and, conservatively, 2024 are flagged preliminary at snapshot time because the final part of 2024 is near the 22-month cutoff. Counts represent reported large-truck crashes, not all commercial motor vehicles or VSP-only responses. Fatalities and injuries are people, not crashes. Vehicles and crashes are distinct units. Fatal crash share = fatal crashes / reported crashes. Year-over-year change compares the last selected year with the preceding year, even if that year is outside the filter.

## Next iteration
Use the official public FMCSA Crash File at https://data.transportation.gov/d/aayw-vxb3 ; multiple vehicles may share one crash report, so validate event keys and aggregate crash-level outcomes without double-counting. Establish jurisdiction and road/corridor mapping using authoritative geographic reference data. Add VMT before calculating exposure-normalized risk. Track source snapshots, missingness and submission lag where fields support them. No patrol staffing or deployment coverage data has been sourced. Power BI and Tableau versions are not included. The public dataset excludes sensitive driver data. Do not infer causation from descriptive associations.

## Checks
Run `python3 validate.py` to verify CSV schema, unique years, nonnegative counts, reconciliation and exact agreement with embedded dashboard data.
