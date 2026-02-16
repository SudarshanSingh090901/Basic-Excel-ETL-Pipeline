import pandas as pd
import logging

def extract_data():
    logging.info("Starting extraction from Excel")

    df = pd.read_excel("data/Sample.xlsx")

    logging.info(f"Extracted {len(df)} rows")
    return df
