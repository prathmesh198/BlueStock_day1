from pathlib import Path
import time
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw" / "live_nav"
RAW.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}
BASE_URL = "https://api.mfapi.in/mf/"

def fetch_scheme(name: str, code: str) -> None:
    url = f"{BASE_URL}{code}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    payload = response.json()

    records = payload.get("data", [])
    if not records:
        print(f"WARNING: No NAV records returned for {name} ({code})")
        return

    df = pd.DataFrame(records)
    df["scheme_code"] = code
    df["scheme_name"] = payload.get("meta", {}).get("scheme_name", name)
   
    output = RAW / f"nav_{code}.csv"
    df.to_csv(output, index=False)
    print(f"Saved {len(df)} NAV rows: {output}")

def main():
    for index, (name, code) in enumerate(SCHEMES.items()):
        try:
            fetch_scheme(name, code)
        except requests.RequestException as exc:
            print(f"HTTP/network error for {name} ({code}): {exc}")
        except (ValueError, KeyError, TypeError) as exc:
            print(f"Invalid API response for {name} ({code}): {exc}")
        if index < len(SCHEMES) - 1:
            time.sleep(0.5)

if __name__ == "__main__":
    main()
