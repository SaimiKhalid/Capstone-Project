
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/countries"


def fetch_countries():

    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data)

    print("\nCOUNTRY DATA")
    print("=" * 80)
    print(df.to_string(index=False))

    # Export CSV
    df.to_csv("exported_countries.csv", index=False)

    print("\nCSV file exported successfully!")
    print("File: exported_countries.csv")

    return df


if __name__ == "__main__":
    fetch_countries()
