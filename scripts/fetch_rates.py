# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx"]
# ///
import httpx

URL = "https://open.er-api.com/v6/latest/USD"


def get_usd_rates(codes: list[str]) -> dict[str, float]:
    with httpx.Client(timeout=15.0) as client:
        resp = client.get(URL)
        resp.raise_for_status()
        rates = resp.json()["rates"]
    return {code: rates[code] for code in codes if code in rates}


if __name__ == "__main__":
    rates = get_usd_rates(["EUR", "GBP", "CAD"])
    for code, rate in rates.items():
        print(f"1 USD = {rate:,.4f} {code}")
