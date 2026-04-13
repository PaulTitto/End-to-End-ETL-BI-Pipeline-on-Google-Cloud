from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.google.cloud.operators.datafusion import CloudDataFusionStartPipelineOperator

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": datetime(2026, 4, 1),
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "employee_data",
    default_args=default_args,
    description="Employee Data DAG",
    schedule='@daily',
    catchup=False,
)

with dag:
    run_script_task = BashOperator(
        task_id="extract_data",
        bash_command="python /home/airflow/gcs/dags/scripts/extract.py",
    )

    start_pipeline = CloudDataFusionStartPipelineOperator(
        location="us-central1",
        pipeline_name="etl_pipeline",
        instance_name="data-fush",
        task_id="start_datafusion_pipeline",
    )

    run_script_task >> start_pipeline