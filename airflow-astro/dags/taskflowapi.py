from airflow import DAG
from airflow.sdk import task
from pendulum import datetime

with DAG(
    dag_id = "math_sequence_dag",
    start_date= datetime(2026, 1,1),
    schedule= '@once',
    catchup= False
) as dag:
    
    @task
    def start_number():
        init_val = 10
        print(f'Start num : {init_val}')
        return init_val
    
    @task
    def add_five(num):
        new_val = num + 5
        print(f"Add 5 : {num} + 5 = {new_val}")
        return new_val
      
    @task
    def mult_two(num):
        new_val = num * 2
        print(f"Mult 2 : {num} * 2 = {new_val}")
        return new_val
    
    @task
    def sub_three(num):
        new_val = num - 3
        print(f"Sub 3 : {num} - 3 = {new_val}")
        return new_val
    
    @task
    def squ_num(num):
        new_val = num ** 2
        print(f"Sq num : {num} ** 2 = {new_val}")
        return new_val
    
    start_val = start_number()
    added_val = add_five(start_val)
    mult_val = mult_two(added_val)
    sub_val = sub_three(mult_val)
    sq_val = squ_num(sub_val)
    
    