import csv
import json
import pickle
import random
from pathlib import Path

import numpy as np
from scipy.sparse import hstack
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

import wf_ml_prediction
import wf_ml_training

csv.field_size_limit(100_000_000)


def calculate_mae(actual_values, predicted_values):
    mae = mean_absolute_error(actual_values, predicted_values)
    return mae


def calculate_rmse(actual_values, predicted_values):
    rmse = root_mean_squared_error(actual_values, predicted_values)
    return rmse


def main():
    project_path = Path(__file__).resolve().parent
    data_folder = project_path / "data_processed"
    processed_folder = project_path / "data_processed"
    models_folder = project_path / "models"
    evaluation_folder = project_path / "evaluation"
    processed_folder.mkdir(exist_ok=True)
    models_folder.mkdir(exist_ok=True)
    evaluation_folder.mkdir(exist_ok=True)

    with (data_folder / "extracted_patent_data.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)
    valid_data = []
    invalid_patent_citation_count = 0
    invalid_inventor_count = 0

    for row in data:
        invalid_record = False
        if row["patent_citation_count"] == "" or row["patent_citation_count"] == "not_provided":
            invalid_patent_citation_count += 1
            invalid_record = True
        if row["inventor_count"] == "" or row["inventor_count"] == "not_provided":
            invalid_inventor_count += 1
            invalid_record = True
        if invalid_record:
            continue
        valid_data.append(row)

    print("Records without valid patent_citation_count:", invalid_patent_citation_count)
    print("Records without valid inventor_count:", invalid_inventor_count)
    random.seed(42)
    random.shuffle(valid_data)
    patent_name_data = []
    patent_place_data = []
    patent_citation_count_data = []
    inventor_count_data = []
    npl_citations_data_target = []
    for row in valid_data:
        patent_name_data.append(row["patent_name"])
        patent_place_data.append(row["patent_place"])
        patent_citation_count_data.append(int(row["patent_citation_count"]))
        inventor_count_data.append(int(row["inventor_count"]))
        npl_citations_data_target.append(len(json.loads(row["citations"])))

    title_vectorizer = CountVectorizer(binary=True)
    patent_name_data = title_vectorizer.fit_transform(patent_name_data)
    countries = sorted(set(patent_place_data))
    country_numbers = {}
    for index, country in enumerate(countries):
        country_numbers[country] = index

    with (models_folder / "country_numbers.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["country", "number"])
        for country, number in country_numbers.items():
            writer.writerow([country, number])

    numerical_patent_place_data = []

    for country in patent_place_data:
        numerical_patent_place_data.append(country_numbers[country])

    patent_place_data = numerical_patent_place_data
    patent_place_data = np.array(patent_place_data).reshape(-1, 1)
    patent_citation_count_data = np.array(patent_citation_count_data).reshape(-1, 1)
    inventor_count_data = np.array(inventor_count_data).reshape(-1, 1)
    input_data = hstack((patent_name_data, patent_place_data, patent_citation_count_data, inventor_count_data))
    input_data = input_data.tocsr()
    split_index = int(len(valid_data) * 0.8)
    training_data = {}
    testing_data = {}
    training_data["input"] = input_data[:split_index]
    testing_data["input"] = input_data[split_index:]
    training_data["npl_citations_data_target"] = npl_citations_data_target[:split_index]
    testing_data["npl_citations_data_target"] = npl_citations_data_target[split_index:]
    with (processed_folder / "training_data.pkl").open("wb") as file:
        pickle.dump(training_data, file)

    with (processed_folder / "testing_data.pkl").open("wb") as file:
        pickle.dump(testing_data, file)

    wf_ml_training.main()
    model_names = [
        "baseline_model",
        "main_model",
        "alternative1_linear_regression",
        "alternative2_lasso_regression",
        "alternative3_ridge_regression",
    ]
    evaluation_results = []
    for model_name in model_names:
        predicted_values = wf_ml_prediction.prediction(model_name)
        mae = calculate_mae(testing_data["npl_citations_data_target"], predicted_values)
        rmse = calculate_rmse(testing_data["npl_citations_data_target"], predicted_values)
        evaluation_results.append([model_name, mae, rmse])

    with (evaluation_folder / "summary.txt").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Dataset", "Method", "MAE", "RMSE"])
        for result in evaluation_results:
            writer.writerow(["Patent testing data", result[0], result[1], result[2]])


if __name__ == "__main__":
    main()
