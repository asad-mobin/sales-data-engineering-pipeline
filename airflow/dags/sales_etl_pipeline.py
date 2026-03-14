from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys

sys.path.append("/opt/project")

from ingestion.extract_api import run_extract
from spark.transformation_sales import run_transform
from warehouse.load_postgres import run_load

default_args = {
    "owner": "asad",
    "retries": 2
}

with DAG(
    dag_id = "production_sales_pipeline",
    start_date = datetime(2024,1,1),
    schedule_interval="@daily",
    catchup=False
) as dag:
    extract = PythonOperator(
        task_id="extract_api",
        python_callable=run_extract
    )

    transform = PythonOperator(
        task_id="spark_transform",
        python_callable=run_transform
    )

    load = PythonOperator(
        task_id="load_warehouse",
        python_callable=run_load
    )

    extract >> transform >> load
    