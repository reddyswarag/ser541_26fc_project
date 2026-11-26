import pickle
from pathlib import Path

import numpy as np


def baseline_prediction(model, input_data):
    total_columns = input_data.shape[1]
    patent_citation_column = total_columns - 2
    patent_citation_count = input_data.getcol(patent_citation_column)
    predicted_values = []
    for index in range(patent_citation_count.shape[0]):
        value = patent_citation_count.getrow(index).sum()
        prediction = model[0] * value + model[1]
        predicted_values.append(prediction)
    return predicted_values


def main_model_prediction(model, input_data):
    predicted_values = model.predict(input_data)
    return predicted_values


def alternative1_linear_regression_prediction(model, input_data):
    predicted_values = model.predict(input_data)
    return predicted_values


def alternative2_lasso_regression_prediction(model, input_data):
    predicted_values = model.predict(input_data)
    return predicted_values


def alternative3_ridge_regression_prediction(model, input_data):
    predicted_values = model.predict(input_data)
    return predicted_values


def prediction(model_name):
    project_path = Path(__file__).resolve().parent
    processed_folder = project_path / "data_processed"
    models_folder = project_path / "models"
    with (processed_folder / "testing_data.pkl").open("rb") as file:
        testing_data = pickle.load(file)
    if model_name == "baseline_model":
        model = np.load(models_folder / "baseline_model.npy")
    else:
        with (models_folder / (model_name + ".pkl")).open("rb") as file:
            model = pickle.load(file)

    input_data = testing_data["input"]
    if model_name == "baseline_model":
        predicted_values = baseline_prediction(model, input_data)
    elif model_name == "main_model":
        predicted_values = main_model_prediction(model, input_data)
    elif model_name == "alternative1_linear_regression":
        predicted_values = alternative1_linear_regression_prediction(model, input_data)
    elif model_name == "alternative2_lasso_regression":
        predicted_values = alternative2_lasso_regression_prediction(model, input_data)
    elif model_name == "alternative3_ridge_regression":
        predicted_values = alternative3_ridge_regression_prediction(model, input_data)

    return predicted_values
