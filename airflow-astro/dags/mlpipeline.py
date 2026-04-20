from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

def preprocess_data():
    print('Pre-processing')

def train_model():
    print("Training Model ...")
    
def eval_model():
    print("Evaluating Model ...")
    
with DAG("ml_pipeline", start_date= datetime(2026,4,1),
         schedule = '@weekly' ) as dag:
    
    preprocess= PythonOperator(task_id = "preprocess_task", python_callable= preprocess_data)
    train = PythonOperator(task_id = "train_task", python_callable= train_model) 
    evaluate = PythonOperator(task_id = "evaluate_task", python_callable= eval_model)    

    preprocess >> train >> evaluate
    