from __future__ import annotations

from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="hello_world",
    start_date=datetime(2025, 1, 1),
    schedule=None,     # manual trigger only
    catchup=False,
    tags=["tutorial"],
) as dag:
    BashOperator(
        task_id="say_hello",
        bash_command="echo 'Hello from Airflow on EKS!'",
    )
