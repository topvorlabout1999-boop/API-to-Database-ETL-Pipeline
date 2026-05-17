from extractor import fetch_crypto_prices
from transformer import transform_crypto_data
from loader import create_database, load_to_database, export_database_to_csv


def main():
    print("Starting API to Database ETL Pipeline...")

    create_database()

    raw_data = fetch_crypto_prices()

    transformed_data = transform_crypto_data(raw_data)

    load_to_database(transformed_data)

    export_database_to_csv()

    print("ETL process completed successfully")


if __name__ == "__main__":
    main()