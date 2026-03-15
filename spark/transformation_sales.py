from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, IntegerType, DoubleType, StringType
import json
import logging
from config import RAW_DATA_PATH, PARQUET_PATH

logging.basicConfig(
    filename="logs/transform.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def transform_data():
    try:
        logging.info("Starting Spark..")

        spark = SparkSession.builder.appName("Sales Data").getOrCreate()

        logging.info("Reading JSON file..")

        with open(RAW_DATA_PATH, "r") as f:
            data = json.load(f)
    
        for item in data:
            item["price"] = float(item["price"])
            item["rating"]["rate"] = float(item["rating"]["rate"])

        schema = StructType([
            StructField("id", IntegerType(), True),
            StructField("title", StringType(), True),
            StructField("price", DoubleType(), True),
            StructField("category", StringType(), True),
            StructField("rating", StructType([
                StructField("rate", DoubleType(), True),
                StructField("count", IntegerType(), True)
            ]), True)
        ])

        df = spark.createDataFrame(data, schema=schema)
        logging.info("Raw data preview..")

        df.show()

        transformed_data = df.select(
            col("id"),
            col("title"),
            col("price"),
            col("category"),
            col("rating.rate").alias("rating"),
            col("rating.count").alias("rating_count")
        )

        logging.info("Transform data..")

        transformed_data.show()

        logging.info("Writing data into parquet..")

        transformed_data.write.mode("overwrite").parquet(PARQUET_PATH)

        logging.info("Transformation complete")
    except Exception as e:
        logging.error(f"Transformation Failed: {e}")
        raise


if __name__=="__main__":
    transform_data()