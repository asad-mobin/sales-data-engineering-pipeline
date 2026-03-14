import pandas as pd
from sqlalchemy import create_engine
from pyspark.sql import SparkSession
import logging
from config import POSTGRES_CONFIG, PARQUET_PATH

logging.basicConfig(
    filename="logs/load.log",
    level=logging.INFO,
    format="%(asctime)s | %(level)s | %(message)s"
)

TABLE_NAME = "products"


def load():
    logging.info("Starting Spark..")
    spark = SparkSession.builder.appName("LoadingData").getOrCreate()

    logging.info("Reading parquet..")
    df = pd.read_parquet(PARQUET_PATH)
    print("Rows in dataframe:", len(df))
    print(df.head())

    logging.info("Pandas..")
    pdf = df
    
    logging.info("Connecting to Database..")
    engine = create_engine(
        f"postgresql://{POSTGRES_CONFIG['user']}:{POSTGRES_CONFIG['password']}"
        f"@{POSTGRES_CONFIG['host']}:{POSTGRES_CONFIG['port']}/{POSTGRES_CONFIG['database']}")
    

    logging.info("Loading to warehouse..")
    pdf.to_sql(TABLE_NAME, engine, if_exists="replace", index=False)
    logging.info("Loading complete")
    spark.stop()

if __name__=="__main__":
    load()