import logging
from datetime import datetime

def mask_mobile(number):
    number=str(number)
    return "XXXXXX" + number[-4:]


def transform_data(df):
    logging.info("Starting transformation")

    df["name"] = df["name"].fillna("UNKNOWN")
    df["city"] = df["city"].fillna("UNKNOWN")



# DPDPA Masking

    df["masked_mobile"]=df["mobile_number"].apply(mask_mobile)

    #ISO 27001 Mapping style audit column

    df["processed_time"]=datetime.now()

    logging.info("Transformation Completed")
    return df