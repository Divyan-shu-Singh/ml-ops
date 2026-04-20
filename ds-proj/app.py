import os
import sys
import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import ElasticNet
from urllib.parse import urlparse
import mlflow
from mlflow.models.signature import infer_signature
import logging

logging.basicConfig(level= logging.WARN)
logger = logging.getLogger(__name__)

def eval_metrics(actual, pred):
    rmse = np.sqrt(mean_squared_error(actual, pred))
    mae = mean_absolute_error(actual, pred)
    r2 = r2_score(actual, pred)
    
    return rmse, mae, r2

if __name__ == "__main__":
    
    csv_path = "https://raw.githubusercontent.com/shrikant-temburwar/Wine-Quality-Dataset/refs/heads/master/winequality-white.csv"
    
    try:
        data = pd.read_csv(csv_path, sep= ";")
    except Exception as e:
        logger.exception("unable to get the data")
        
    train, test = train_test_split(data)
    
    train_x = train.drop(["quality"], axis = 1)
    test_x = test.drop(["quality"], axis = 1)
    train_y = train[["quality"]]
    test_y = test[["quality"]]
    
    alpha = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    l1_ratio = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    
    with mlflow.start_run():
        lr = ElasticNet(alpha= alpha, l1_ratio= l1_ratio, random_state= 42)
        lr.fit(train_x, train_y)
        predicted_qualities = lr.predict(test_x)
        
        (rmse, mae, r2) = eval_metrics(test_y, predicted_qualities)
        
        print("Elastic model apha : {:f}, l1_ratio : {:f}".format(alpha, l1_ratio))
        print("RMSE: %s" % rmse)
        print("MAE: %s" % mae)
        print("R2: %s" % r2)
        
        
        mlflow.log_param("alpha",alpha)
        mlflow.log_param("alpha",alpha)
        mlflow.log_metric("rmse",rmse)
        mlflow.log_metric("r2", r2)
        mlflow.log_metric("mae", mae)
        
        mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI",""))
        tracking_url_type = urlparse(mlflow.get_tracking_uri()).scheme
        
        if tracking_url_type != "file":
            mlflow.sklearn.log_model(
                lr, "model", registered_model_name= "ElasticnetWine"
            )
        else:
            mlflow.sklearn.log_model(
                lr, "model"
            )