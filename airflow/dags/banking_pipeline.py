from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="banking_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@hourly",
    catchup=False
) as dag:

    run_dbt = BashOperator(
        task_id="run_dbt",
        bash_command="cd ~/banking-data-platform/dbt/banking_dbt && dbt run"
    )