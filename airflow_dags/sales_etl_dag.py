from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests

def extract():
    print("Extracting data from API")
    res = requests.get("https://jsonplaceholder.typicode.com/posts")
    print(res.json()[:3])

def transform():
    print("Transforming..")

def load():
    print("Loading Data..")

with DAG(
    dag_id="sales_etl_pipeline",
    start_date=datetime(2024,1,1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    t1 = PythonOperator(task_id="extract_task", python_callable=extract)
    t2 = PythonOperator(task_id="transform_task", python_callable=transform)
    t3 = PythonOperator(task_id="loading_task", python_callable=load)

    t1 >> t2 >> t3


