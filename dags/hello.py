from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG("hello", start_date=datetime(2025, 1, 1), schedule=None, catchup=False):
    BashOperator(
        task_id="dbt_version",
        bash_command="/home/airflow/dbt_venv/bin/dbt --version",
    )