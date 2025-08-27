from airflow import DAG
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
    'owner':'airflow',
}

with DAG(
    'python-args-operator',
    start_date = datetime(2025,7,25),
    default_args=default_args
    ) as dag:

    def extract():
        print("This is extract function, accept no args")

    def transform(args):
        print("The accepted args is::", args)

    def load(a1,a2):
        print("It accepts two args")
        print("Args1:",a1)
        print("Args2:",a2)


    task1 = PythonOperator(
        task_id='EXTRACT',
        python_callable=extract,
        dag=dag
    )

    task2 = PythonOperator(
        task_id = 'TRANSFORM',
        python_callable=transform,
        op_args=['You can do it!'],
        dag=dag
    )

    task3= PythonOperator(
        task_id = 'LOAD',
        python_callable=load,
        op_args =['Never','Settle'],
        dag=dag
    )

task1 >> task2 >> task3



