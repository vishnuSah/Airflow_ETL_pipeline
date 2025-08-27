from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime, date
import sys
import os

python_path = "/opt/airflow/python_code"
sys.path.append(python_path)

# print(os.path.abspath(python_path))
# print(sys.path)

from countries import *

default_args = {
    'owner': 'airflow',
    'start_date' : datetime(2025,7,18),
}

with DAG(
    dag_id='example-first-dag',
    default_args=default_args,

) as dag:
    
    def hello_world():
        print('Hello, World!')

    def say_goodbye():
        print('Goodbye')

    
    task1 = PythonOperator(
        task_id = 'hello',
        python_callable=hello_world,
        dag=dag,
    )

    task2 = PythonOperator(
        task_id = 'bye',
        python_callable=say_goodbye,
        dag=dag,
    )

    task1 >> task2

