from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "data" / "raw"
REPORT_DIR = ROOT / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def normalize_name(value: str) -> str:
    return str(value).strip().lower().replace(" ", "_").replace("-", "_")


def find_column(df: pd.DataFrame, candidates: list[str]):
    columns = {normalize_name(col): col for col in df.columns}
    for candidate in candidates:
        if normalize_name(candidate) in columns:
            return columns[normalize_name(candidate)]
    return None


def show_unique_values(df: pd.DataFrame, label: str, candidates: list[str], report: list[str]):
    col = find_column(df, candidates)
    if col is None:
        message = f"{label}: column not found (checked {', '.join(candidates)})"
        print(message)
        report.append(f"- {message}")
        return
    values = sorted(df[col].dropna().astype(str).str.strip().unique().tolist())
    print(f"\nUnique {label} ({len(values)}):")
    for value in values:
        print(f"  - {value}")
    report.append(f"- Unique {label} ({len(values)}): {values}")


def main():
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {RAW_DIR}. Add the supplied CSV datasets and run again.")
        return

    report = ["# Day 1 – Data quality summary", "", f"CSV files discovered: {len(csv_files)}", ""]
    loaded: dict[str, pd.DataFrame] = {}

    if len(csv_files) != 10:
        warning = f"Expected 10 supplied CSV datasets; found {len(csv_files)} CSV files in data/raw."
        print(f"WARNING: {warning}")
        report += [f"> WARNING: {warning}", ""]

    for path in csv_files:
        print("\n" + "=" * 88)
        print(f"FILE: {path.name}")
        try:
            df = pd.read_csv(path)
            loaded[path.stem.lower()] = df
            print(".shape:\n", df.shape)
            print(".dtypes:\n", df.dtypes)
            print(".head():\n", df.head())

            missing_by_col = df.isna().sum()
            missing_by_col = missing_by_col[missing_by_col > 0].to_dict()
            duplicate_rows = int(df.duplicated().sum())
            report += [
                f"## {path.name}",
                f"- Shape: {df.shape}",
                f"- Dtypes: {df.dtypes.astype(str).to_dict()}",
                f"- Missing values by column: {missing_by_col or 'None'}",
                f"- Duplicate rows: {duplicate_rows}",
            ]
            if missing_by_col or duplicate_rows:
                print("ANOMALIES: missing values:", missing_by_col, "| duplicate rows:", duplicate_rows)
            else:
                print("ANOMALIES: no missing cells or duplicate rows detected")
            report.append("")
        except Exception as exc:
            print(f"ERROR reading {path.name}: {exc}")
            report += [f"## {path.name}", f"- ERROR: {exc}", ""]

    # Locate fund master and NAV history by filename.
    fund_master = next((df for name, df in loaded.items() if "fund_master" in name or name in {"fundmaster", "master"}), None)
    nav_history = next((df for name, df in loaded.items() if "nav_history" in name or name in {"navhistory", "nav_hist"}), None)

    if fund_master is not None:
        print("\n" + "=" * 88 + "\nFUND MASTER EXPLORATION")
        report += ["## Fund master exploration"]
        show_unique_values(fund_master, "fund houses", ["fund_house", "fundhouse", "amc", "fund_house_name"], report)
        show_unique_values(fund_master, "categories", ["category", "scheme_category"], report)
        show_unique_values(fund_master, "sub-categories", ["sub_category", "subcategory", "scheme_sub_category"], report)
        show_unique_values(fund_master, "risk grades", ["risk_grade", "risk", "riskometer", "risk_level"], report)
        report.append("")
    else:
        report += ["## Fund master exploration", "- Skipped: no filename containing 'fund_master' or 'master' was found.", ""]

    if fund_master is not None and nav_history is not None:
        master_code_col = find_column(fund_master, ["scheme_code", "amfi_code", "scheme code", "code"])
        nav_code_col = find_column(nav_history, ["scheme_code", "amfi_code", "scheme code", "code"])
        report.append("## AMFI scheme-code validation")
        if master_code_col and nav_code_col:
            master_codes = set(fund_master[master_code_col].dropna().astype(str).str.strip())
            nav_codes = set(nav_history[nav_code_col].dropna().astype(str).str.strip())
            missing_codes = sorted(master_codes - nav_codes)
            report += [
                f"- Fund master scheme-code column: `{master_code_col}`",
                f"- NAV history scheme-code column: `{nav_code_col}`",
                f"- Unique codes in fund_master: {len(master_codes)}",
                f"- Unique codes in nav_history: {len(nav_codes)}",
                f"- Codes in fund_master absent from nav_history: {len(missing_codes)}",
                f"- Missing codes: {missing_codes if missing_codes else 'None'}",
                "- Result: PASS" if not missing_codes else "- Result: REVIEW REQUIRED",
                "",
            ]
            print("\nAMFI code validation:", "PASS" if not missing_codes else "REVIEW REQUIRED")
            print(f"Master codes: {len(master_codes)} | NAV codes: {len(nav_codes)} | Missing: {len(missing_codes)}")
            if missing_codes:
                print("Codes absent from nav_history:", missing_codes)
        else:
            report += ["- Could not identify scheme-code columns in both files; inspect column names.", ""]
    else:
        report += ["## AMFI scheme-code validation", "- Skipped: fund_master and/or nav_history CSV was not found.", ""]

    output = REPORT_DIR / "data_quality_summary.md"
    output.write_text("\n".join(report), encoding="utf-8")
    print(f"\nData quality report written to: {output}")


if __name__ == "__main__":
    main()
