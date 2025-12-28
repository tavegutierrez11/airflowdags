from __future__ import annotations

from datetime import datetime
from airflow import DAG
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator

with DAG(
    dag_id="k8s_job_example",
    start_date=datetime(2025, 1, 1),
    schedule=None,   # trigger manually
    catchup=False,
    tags=["k8s", "production-ish"],
) as dag:

    run = KubernetesPodOperator(
        task_id="run_in_k8s",
        name="airflow-k8s-job",
        namespace="default",          # CHANGE if your airflow is not in default
        image="python:3.11-slim",
        cmds=["bash", "-lc"],
        arguments=["python -c \"print('hello from inside a k8s pod')\""],
        get_logs=True,
        is_delete_operator_pod=True,
    )

