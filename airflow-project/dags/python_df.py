from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.dummy import DummyOperator
from datetime import datetime
import sys
import os

python_path = "/opt/airflow/python_code"
sys.path.append(python_path)

# print(os.path.abspath(python_path))
# print(sys.path)

from countries import extract_data
from transform_countries import transform_data
from load_countries import load_to_database

default_args = {
    'owner':'airflow',
    'start_date':datetime(2025,8,20),
    'schedule_interval': None
}

with DAG(
    'Extract_Transform_Load',
    default_args=default_args,
    
) as dag:
    
    def extract_transform_load():
        try:
            df = extract_data()
            print(df)
            transformed_df = transform_data(df)
            load_to_database(transformed_df)

        except Exception as ex:
            print(ex)
    
    start_task = DummyOperator(task_id='start', dag=dag)
    end_task = DummyOperator(task_id='end', dag=dag)

    # extract=PythonOperator(
    #     task_id = 'extract',
    #     python_callable= main,
    #     dag=dag
    # )

    extract_transform = PythonOperator(
        task_id= 'extract_transform_load',
        python_callable=extract_transform_load,
        dag=dag
    )

start_task >> extract_transform >> end_task