import pandas as pd
from datetime import datetime
from config import CRYPTO_IDS, VS_CURRENCY


def transform_crypto_data(raw_data):
    """
    Transform step:
    แปลง JSON จาก API ให้เป็นตาราง DataFrame
    """

    records = []
    collected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for api_id, symbol in CRYPTO_IDS.items():
        price = raw_data.get(api_id, {}).get(VS_CURRENCY)

        if price is not None:
            records.append({
                "api_id": api_id,
                "symbol": symbol,
                "price_usd": float(price),
                "collected_at": collected_at
            })

    df = pd.DataFrame(records)

    print("Data transformed successfully")
    return df