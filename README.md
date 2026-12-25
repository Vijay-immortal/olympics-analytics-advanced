# Olympics Analytics — Advanced

**Original:** [Olympics_Analytics](https://github.com/Vijay-immortal/Olympics_Analytics) (relational athlete/event tables, EDA + Power BI questions).
**This version** asks statistical questions instead of only descriptive ones: medal concentration (Gini), host-nation effect, gender trend, age-by-sport.

> ⚠️ Data is a **simulated Olympic-style medal dataset** (9,600 medal rows, 1996–2024, 15 countries, 10 sports) generated in `src/run.py` — **not official results**. It mirrors athlete-event structure so the methods transfer 1:1 to the real Kaggle/Olympedia tables. Do not quote these as real Olympic facts.

## Results (computed, simulated data)
- Medal concentration is stable: Gini 0.227–0.272 across Games; top-5 countries take ~48–54% of medals.
- Host effect: host medal share averages **+3.23 percentage points** vs that country's average share in other Games (all 8 hosts positive in this simulation, where a host boost was built in — method check, not a discovery).
- Female medal share rises 34.2% (1996) → 49.0% (2024) in the simulation's trend.
- Age-by-sport profiles in `outputs/age_by_sport.csv`.

## Run
```bash
pip install -r requirements.txt && python src/run.py && python -m pytest tests -q
```
## Limitations
Simulated strengths/host boost are assumptions; real version should join the original repo's person/event/medal tables and add significance tests + per-capita/GDP normalisation.
## Recruiter talking points
Gini as a concentration metric; host effect as share-vs-own-baseline (not raw counts); why normalisation changes country rankings.
