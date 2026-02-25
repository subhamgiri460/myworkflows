from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

def hello_hf():
    print("Airflow is running on HF Spaces!")

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'hf_test_dag',
    default_args=default_args,
    description='A simple testing DAG',
    schedule_interval=None, # Manual trigger only
    catchup=False
) as dag:

    t1 = PythonOperator(
        task_id='say_hello',
        python_callable=hello_hf,
    )
