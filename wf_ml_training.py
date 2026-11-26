import pickle
from pathlib import Path

import numpy as np
from sklearn.linear_model import Lasso, LinearRegression, Ridge, SGDRegressor


def baseline_model(train_data, test_data):
    total_columns = train_data["input"].shape[1]
    patent_citation_column = total_columns - 2
    patent_citation_count = train_data["input"].getcol(patent_citation_column)

    a = []
    for index in range(patent_citation_count.shape[0]):
        value = patent_citation_count.getrow(index).sum()
        a.append([value, 1])
    a = np.array(a)
    b = np.array(test_data)
    coefficients = np.linalg.inv(np.dot(a.T, a))
    coefficients = np.dot(coefficients, a.T)
    coefficients = np.dot(coefficients, b)
    project_path = Path(__file__).resolve().parent
    models_folder = project_path / "models"
    models_folder.mkdir(exist_ok=True)
    np.save(models_folder / "baseline_model.npy", coefficients)


def main_model(train_data, test_data):
    model = SGDRegressor(eta0=0.001, max_iter=100)
    model.fit(train_data["input"], test_data)
    project_path = Path(__file__).resolve().parent
    models_folder = project_path / "models"
    with (models_folder / "main_model.pkl").open("wb") as file:
        pickle.dump(model, file)


def alternative1_linear_regression(train_data, test_data):
    model = LinearRegression()
    model.fit(train_data["input"], test_data)
    project_path = Path(__file__).resolve().parent
    models_folder = project_path / "models"
    models_folder.mkdir(exist_ok=True)
    with (models_folder / "alternative1_linear_regression.pkl").open("wb") as file:
        pickle.dump(model, file)


def alternative2_lasso_regression(train_data, test_data):
    model = Lasso(alpha=0.01, max_iter=1000)
    model.fit(train_data["input"], test_data)
    project_path = Path(__file__).resolve().parent
    models_folder = project_path / "models"
    models_folder.mkdir(exist_ok=True)
    with (models_folder / "alternative2_lasso_regression.pkl").open("wb") as file:
        pickle.dump(model, file)


def alternative3_ridge_regression(train_data, test_data):
    model = Ridge(alpha=0.01)
    model.fit(train_data["input"], test_data)
    project_path = Path(__file__).resolve().parent
    models_folder = project_path / "models"
    models_folder.mkdir(exist_ok=True)
    with (models_folder / "alternative3_ridge_regression.pkl").open("wb") as file:
        pickle.dump(model, file)


def main():
    project_path = Path(__file__).resolve().parent
    processed_folder = project_path / "data_processed"
    with (processed_folder / "training_data.pkl").open("rb") as file:
        training_data = pickle.load(file)
    baseline_model(training_data, training_data["npl_citations_data_target"])
    main_model(training_data, training_data["npl_citations_data_target"])
    alternative1_linear_regression(training_data, training_data["npl_citations_data_target"])
    alternative2_lasso_regression(training_data, training_data["npl_citations_data_target"])
    alternative3_ridge_regression(training_data, training_data["npl_citations_data_target"])


if __name__ == "__main__":
    main()
