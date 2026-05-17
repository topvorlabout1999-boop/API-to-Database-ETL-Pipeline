import requests
from config import API_URL, CRYPTO_IDS, VS_CURRENCY


def fetch_crypto_prices():
    """
    Extract step:
    ดึงข้อมูลราคา crypto จาก CoinGecko API
    """

    ids = ",".join(CRYPTO_IDS.keys())

    params = {
        "ids": ids,
        "vs_currencies": VS_CURRENCY
    }

    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        print("Data extracted from API successfully")

        return data

    except requests.exceptions.RequestException as error:
        print(f"Error extracting data from API: {error}")
        return {}