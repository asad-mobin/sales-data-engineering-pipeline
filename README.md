This project demonstrates a production style data engineering pipeline that extracts product sales data from an API, transform using Pyspark, stores the processed data in Parquet format(data lake layer) and loads the final dataset into a PostgresSQL data warehouse. The pipeline follows architecture with seperate ingestion, transformation and warehouse loading layers.

