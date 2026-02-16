import logging
import os

from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

# ensure logs folder exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def main():

    logging.info("Starting ETL Pipeline")

    df = extract_data()
    df = transform_data(df)
    load_data(df)

    logging.info("Pipeline finished successfully")

if __name__ == "__main__":
    main()
