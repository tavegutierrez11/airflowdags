from __future__ import annotations

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator

with DAG(
    dag_id="k8s_flow_example",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=2)},
    tags=["k8s", "flow"],
) as dag:

    start = EmptyOperator(task_id="start")

    extract = KubernetesPodOperator(
        task_id="extract",
        name="extract-job",
        namespace="airflow",  # <-- keep same namespace as your Airflow SA unless you did RBAC for another ns
        image="python:3.11-slim",
        cmds=["bash", "-lc"],
        arguments=["python -c \"print('extract: pull data')\""],
        get_logs=True,
        is_delete_operator_pod=True,
    )

    transform = KubernetesPodOperator(
        task_id="transform",
        name="transform-job",
        namespace="airflow",
        image="python:3.11-slim",
        cmds=["bash", "-lc"],
        arguments=["python -c \"print('transform: process data')\""],
        get_logs=True,
        is_delete_operator_pod=True,
    )

    load = KubernetesPodOperator(
        task_id="load",
        name="load-job",
        namespace="airflow",
        image="python:3.11-slim",
        cmds=["bash", "-lc"],
        arguments=["python -c \"print('load: write results')\""],
        get_logs=True,
        is_delete_operator_pod=True,
    )

    end = EmptyOperator(task_id="end")

    start >> extract >> transform >> load >> end
