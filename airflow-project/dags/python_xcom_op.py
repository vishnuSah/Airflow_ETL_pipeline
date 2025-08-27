from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, date 

default_args = {
    'owner':'airflow',
}

with DAG(
    'python-xcom-operator',
    start_date = datetime(2025,7,25),
    default_args=default_args
    ) as dag:

    def extract():
        print("This is extract function")
        return "You can do !t"

    def transform(args, ti):
        args = ti.xcom_pull('EXTRACT')
        print("Type of return value:", type(args))
        print("The accepted args is::", args)

    def load(a1,a2):
        print("It accepts two args")
        print("Args1:",a1)
        print("Args2:",a2)


    task1 = PythonOperator(
        task_id='EXTRACT',
        python_callable=extract,
        do_xcom_push = True,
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



