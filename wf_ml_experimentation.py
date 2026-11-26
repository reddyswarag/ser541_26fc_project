import csv
import pickle
import random
from pathlib import Path

import numpy as np
from scipy.sparse import hstack
from sklearn.feature_extraction.text import CountVectorizer


def predict_npl(
    model, title_vectorizer, country_numbers, patent_name, patent_place, patent_citation_count, inventor_count
):

    title_data = title_vectorizer.transform([patent_name])
    numerical_data = np.array([[country_numbers[patent_place], patent_citation_count, inventor_count]])
    input_data = hstack((title_data, numerical_data)).tocsr()
    predicted_value = model.predict(input_data)[0]
    return predicted_value


def average_non_us_prediction(
    model, title_vectorizer, country_numbers, patent_name, patent_citation_count, inventor_count
):

    predictions = []
    for country in country_numbers:
        if country == "US":
            continue
        predicted_value = predict_npl(
            model, title_vectorizer, country_numbers, patent_name, country, patent_citation_count, inventor_count
        )
        predictions.append(predicted_value)
    return np.mean(predictions)


def main():

    #  retrieving the data

    project_path = Path(__file__).resolve().parent
    processed_folder = project_path / "data_processed"
    models_folder = project_path / "models"
    csv.field_size_limit(100_000_000)
    with (processed_folder / "extracted_patent_data.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)
    valid_data = []
    for row in data:
        if row["patent_citation_count"] == "" or row["patent_citation_count"] == "not_provided":
            continue
        if row["inventor_count"] == "" or row["inventor_count"] == "not_provided":
            continue
        valid_data.append(row)
    random.seed(42)
    random.shuffle(valid_data)
    split_index = int(len(valid_data) * 0.8)
    with (processed_folder / "testing_data.pkl").open("rb") as file:
        testing_data = pickle.load(file)
    with (models_folder / "alternative2_lasso_regression.pkl").open("rb") as file:
        model = pickle.load(file)

    #  Selected top 2 records from the test dataset to display the output of predictions
    selected_indices = [0, 1]
    for index in selected_indices:
        original_record = valid_data[split_index + index]
        input_data = testing_data["input"][index]
        predicted_value = model.predict(input_data)[0]
        actual_value = testing_data["npl_citations_data_target"][index]
        print("Patent Name:", original_record["patent_name"])
        print("Patent Place:", original_record["patent_place"])
        print("Patent Citation Count:", original_record["patent_citation_count"])
        print("Inventor Count:", original_record["inventor_count"])
        print("Actual NPL Citation Count:", actual_value)
        print("Predicted NPL Citation Count:", predicted_value)

    # Creating patent title names csv for reference and also for later experimentations
    patent_names = []
    for row in valid_data:
        patent_names.append(row["patent_name"])
    title_vectorizer = CountVectorizer(binary=True)
    title_vectorizer.fit(patent_names)
    words = title_vectorizer.get_feature_names_out()
    with (models_folder / "patent_title_words.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["column_index", "word"])
        for index, word in enumerate(words):
            if word.isalpha():
                writer.writerow([index, word])
    print("Alphabetic patent title words saved to models/patent_title_words.csv")

    # creating country numbers assigned for reference and later experimentation
    with (models_folder / "country_numbers.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        country_numbers = {}
        for row in reader:
            country_numbers[row["country"]] = int(row["number"])

    # selecting the words according to the fields for engineering the sample inputs

    original_record = valid_data[split_index]
    patent_name = original_record["patent_name"]
    patent_place = original_record["patent_place"]
    inventor_count = int(original_record["inventor_count"])
    citation_values = [0, 5, 10, 20, 50, 100]
    title_categories = {
        "Research": "semiconductor transistor silicon wafer artificial intelligence neural learning language model llm",
        "Mechanical": "mechanical gear shaft bearing",
        "Appearance": "ornamental decorative texture",
    }

    print("\nSelected Binary Word Features:")
    for category, title in title_categories.items():
        title_data = title_vectorizer.transform([title])
        print("\nCategory:", category)
        for word in title.split():
            if word in title_vectorizer.vocabulary_:
                index = title_vectorizer.vocabulary_[word]
                print("Word:", word, "Column:", index, "Value:", 1)
            else:
                print("Word:", word, "Not present in vocabulary")
        print("Total active word features:", title_data.nnz)

    fixed_citation_count = 20
    fixed_country = "US"

    print("\nH1: Patent Citation Count")

    print("Patent Title:", patent_name)
    print("Patent Country:", patent_place)
    print("Inventor Count:", inventor_count)
    for citation_count in citation_values:
        predicted_value = predict_npl(
            model, title_vectorizer, country_numbers, patent_name, patent_place, citation_count, inventor_count
        )
        print("Patent Citations:", citation_count, "Predicted NPL:", predicted_value)

    print("\nH2: Patent Name")

    print("Patent Citation Count:", fixed_citation_count)
    print("Patent Country:", fixed_country)
    for category, title in title_categories.items():
        predicted_value = predict_npl(
            model, title_vectorizer, country_numbers, title, fixed_country, fixed_citation_count, inventor_count
        )
        print("Category:", category, "Title:", title, "Predicted NPL:", predicted_value)

    print("\nH3: Patent Place")

    research_title = title_categories["Research"]
    us_prediction = predict_npl(
        model, title_vectorizer, country_numbers, research_title, "US", fixed_citation_count, inventor_count
    )
    non_us_prediction = average_non_us_prediction(
        model, title_vectorizer, country_numbers, research_title, fixed_citation_count, inventor_count
    )
    print("US Predicted NPL:", us_prediction)
    print("Non-US Average Predicted NPL:", non_us_prediction)

    print("\nH4: Patent Citation Count and Patent Name")

    for category, title in title_categories.items():
        print("\nCategory:", category)

        for citation_count in citation_values:
            predicted_value = predict_npl(
                model, title_vectorizer, country_numbers, title, fixed_country, citation_count, inventor_count
            )
            print("Patent Citations:", citation_count, "Predicted NPL:", predicted_value)

    print("\nH5: Patent Citation Count and Patent Place")

    for citation_count in citation_values:
        us_prediction = predict_npl(
            model, title_vectorizer, country_numbers, research_title, "US", citation_count, inventor_count
        )

        non_us_prediction = average_non_us_prediction(
            model, title_vectorizer, country_numbers, research_title, citation_count, inventor_count
        )

        print("Patent Citations:", citation_count, "US:", us_prediction, "Non-US Average:", non_us_prediction)

    print("\nH6: Patent Name and Patent Place")

    for category, title in title_categories.items():
        us_prediction = predict_npl(
            model, title_vectorizer, country_numbers, title, "US", fixed_citation_count, inventor_count
        )
        non_us_prediction = average_non_us_prediction(
            model, title_vectorizer, country_numbers, title, fixed_citation_count, inventor_count
        )
        print("Category:", category, "US:", us_prediction, "Non-US Average:", non_us_prediction)


if __name__ == "__main__":
    main()
