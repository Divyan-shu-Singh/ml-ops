from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

def start_number(**context):
    context["ti"].xcom_push(key='current_value', value=10)
    print("starting number 10")
    
def add_five(**context):
    current_value = context["ti"].xcom_pull(key='current_value', task_ids='start_task')
    new_val = current_value + 5
    context["ti"].xcom_push(key='current_value', value=new_val)
    print(f"Added 5 to {current_value}, new val : {new_val}")
    
def multiply_by_two(**context):
    current_value = context['ti'].xcom_pull(key='current_value', task_ids='add_5_task')
    new_val = current_value * 2
    context["ti"].xcom_push(key='current_value', value=new_val)
    print(f"Multiplied 2 to {current_value}, new val : {new_val}")
    
def subtract_by_3(**context):
    current_value = context['ti'].xcom_pull(key='current_value', task_ids='multiply_2_task')
    new_val = current_value - 3
    context["ti"].xcom_push(key='current_value', value=new_val)
    print(f"Subtracted 3 from {current_value}, new val : {new_val}")
    
def square_number(**context):
    current_value = context['ti'].xcom_pull(key='current_value', task_ids='sub_3_task')
    new_val = current_value ** 2
    context["ti"].xcom_push(key='current_value', value=new_val)
    print(f"Squared {current_value}, new val : {new_val}")
    
with DAG(
    dag_id="math_seq",
    start_date=datetime(2026, 1, 1),
    schedule='@once',
    catchup=False
) as dag:

    start_task = PythonOperator(
        task_id="start_task",
        python_callable=start_number
    )

    add_5_task = PythonOperator(
        task_id="add_5_task",
        python_callable=add_five
    )

    multi_by2_task = PythonOperator(
        task_id="multiply_2_task",
        python_callable=multiply_by_two
    )

    sub_by3_task = PythonOperator(
        task_id="sub_3_task",
        python_callable=subtract_by_3
    )

    square_num = PythonOperator(
        task_id="square_task",
        python_callable=square_number
    )

    start_task >> add_5_task >> multi_by2_task >> sub_by3_task >> square_num