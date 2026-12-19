# Mutual Fund Analytics – Day 1 ETL

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Add the source data

Copy the 10 CSV files supplied by your team into `data/raw/`. Keep the original filenames, especially the files representing `fund_master` and `nav_history` so the validation script can identify them.

## Run the workflow

```powershell
python live_nav_fetch.py
python data_ingestion.py
```

`data_ingestion.py` loads every CSV found in `data/raw/`, prints `.shape`, `.dtypes`, and `.head()` for each, reports missing values and duplicate rows, explores unique fund-house/category/sub-category/risk-grade values from the fund master, and compares AMFI scheme codes in fund master against nav history. It writes `reports/data_quality_summary.md`.

`live_nav_fetch.py` fetches NAV history from mfapi.in for these schemes and saves one raw CSV per scheme in `data/raw/`:

- HDFC Top 100 Direct – 125497
- SBI Bluechip – 119551
- ICICI Bluechip – 120503
- Nippon Large Cap – 118632
- Axis Bluechip – 119092
- Kotak Bluechip – 120841

## AMFI scheme codes

The scheme code is the numeric identifier used by MFAPI/AMFI to identify a mutual-fund scheme. Treat it as an identifier (string/integer), not as a value whose digits should be decoded into fund attributes. Use the fund-master metadata columns for AMC, category, sub-category and risk grade.

## Git commit

```powershell
git add .
git commit -m "Day 1: Data ingestion complete"
```

To push to GitHub, create an empty repository and use its actual URL:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Do not commit confidential source datasets unless your team allows it.
