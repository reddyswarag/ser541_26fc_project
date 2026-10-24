"""Swarag Reddy Battu"""
import csv
import json
import math
from pathlib import Path

import matplotlib.pyplot as plt

feature_names = ["citation_count", "inventor_count", "patent_citation_count", "npl_citation_percentage"]
feature_labels = {
    "citation_count": "NPL citations per patent",
    "inventor_count": "Inventors per patent",
    "patent_citation_count": "Patent references per patent",
    "npl_citation_percentage": "NPL references (% of all references)",
}


def read_count(value, field_name, row_number):
    """Convert an available count to an integer; keep missing values missing."""
    if value == "" or value == "not_provided":
        return None

    try:
        number = int(value)
    except ValueError as error:
        raise ValueError(f"Invalid {field_name} in CSV row {row_number}: {value}") from error

    if number < 0:
        raise ValueError(f"Negative {field_name} in CSV row {row_number}: {value}")

    return number


def load_data(input_csv_path):
    """Read each patent and calculate the selected quantitative features."""
    csv.field_size_limit(100_000_000)
    data = {}
    for feature in feature_names:
        data[feature] = []

    country_counts = {}
    total_patents = 0

    with input_csv_path.open("r", encoding="utf-8", newline="") as input_csv:
        csv_reader = csv.DictReader(input_csv)
        expected_columns = ["patent_name", "patent_place", "citations", "inventor_count", "patent_citation_count"]
        if csv_reader.fieldnames != expected_columns:
            raise ValueError("Unexpected columns in patents_with_citations.csv")

        for row in csv_reader:
            total_patents += 1
            row_number = total_patents + 1
            citations = json.loads(row["citations"])

            if not isinstance(citations, list):
                raise ValueError(f"Citations are not a list in CSV row {row_number}")
            if len(citations) == 0:
                raise ValueError(f"A patent has no NPL citations in CSV row {row_number}")

            citation_count = len(citations)
            inventor_count = read_count(row["inventor_count"], "inventor_count", row_number)
            patent_citation_count = read_count(row["patent_citation_count"], "patent_citation_count", row_number)

            npl_citation_percentage = None
            if patent_citation_count is not None:
                total_references = citation_count + patent_citation_count
                npl_citation_percentage = citation_count / total_references * 100

            data["citation_count"].append(citation_count)
            data["inventor_count"].append(inventor_count)
            data["patent_citation_count"].append(patent_citation_count)
            data["npl_citation_percentage"].append(npl_citation_percentage)

            country = row["patent_place"]
            """print(country)"""
            if country == "" or country == "not_provided":
                country = "not_provided"
            if country not in country_counts:
                country_counts[country] = 0
            country_counts[country] += 1

    if total_patents == 0:
        raise ValueError("The filtered patent CSV is empty")

    return data, country_counts, total_patents


def save_summary(data, country_counts, total_patents, summary_path):
    """Save minimum, maximum, median, missing values, and country frequencies."""
    with summary_path.open("w", encoding="utf-8") as output_file:
        output_file.write("USPTO PATENT DATASET: SUMMARY STATISTICS\n")
        output_file.write(f"Patents with at least one NPL citation: {total_patents:,}\n")
        output_file.write("Population: USPTO patents with NPL citations in the processed dataset.\n\n")
        output_file.write("QUANTITATIVE FEATURES\n")
        output_file.write(f"{'Feature':<28} {'Min':>12} {'Max':>12} {'Median':>12} {'Available':>12} {'Missing':>12}\n")

        for feature in feature_names:
            valid_values = []
            for value in data[feature]:
                if value is not None:
                    valid_values.append(value)

            missing_count = total_patents - len(valid_values)
            if len(valid_values) == 0:
                output_file.write(f"{feature:<28} {'N/A':>12} {'N/A':>12} {'N/A':>12} {0:>12} {missing_count:>12}\n")
                continue

            valid_values.sort()
            minimum = valid_values[0]
            maximum = valid_values[-1]
            middle = len(valid_values) // 2

            if len(valid_values) % 2 == 1:
                median = valid_values[middle]
            else:
                median = (valid_values[middle - 1] + valid_values[middle]) / 2

            output_file.write(f"{feature:<28} {minimum:>12.2f} {maximum:>12.2f} {median:>12.2f} ")
            output_file.write(f"{len(valid_values):>12,} {missing_count:>12,}\n")

        output_file.write("\nQUALITATIVE FEATURE: FIRST-LISTED INVENTOR COUNTRY\n")
        output_file.write(f"Number of categories (including not_provided): {len(country_counts)}\n")
        highest = max(country_counts.values())
        lowest = min(country_counts.values())
        most_frequent = []
        least_frequent = []

        for country in sorted(country_counts):
            if country_counts[country] == highest:
                most_frequent.append(country)
            if country_counts[country] == lowest:
                least_frequent.append(country)

        output_file.write(f"Most frequent: {', '.join(most_frequent)} ({highest:,} patents each)\n")
        output_file.write(f"Least frequent: {', '.join(least_frequent)} ({lowest:,} patents each)\n")
        output_file.write("\nALL COUNTRY FREQUENCIES\n")

        for country in sorted(country_counts):
            output_file.write(f"{country}: {country_counts[country]:,}\n")


def calculate_correlation(first_values, second_values):
    """Calculate Pearson's r using the patents where both features are present."""
    valid_first = []
    valid_second = []

    for index in range(len(first_values)):
        first = first_values[index]
        second = second_values[index]
        if first is not None and second is not None:
            valid_first.append(first)
            valid_second.append(second)

    total = len(valid_first)
    if total < 2:
        return None, total

    first_average = sum(valid_first) / total
    second_average = sum(valid_second) / total
    numerator = 0
    first_squares = 0
    second_squares = 0

    for index in range(total):
        first_difference = valid_first[index] - first_average
        second_difference = valid_second[index] - second_average
        numerator += first_difference * second_difference
        first_squares += first_difference * first_difference
        second_squares += second_difference * second_difference

    if first_squares == 0 or second_squares == 0:
        return None, total

    correlation = numerator / math.sqrt(first_squares * second_squares)
    return correlation, total


def save_correlations(data, correlations_path):
    """Save a complete Pearson correlation matrix for all numeric features."""
    correlations = {}
    sample_sizes = {}

    for first in feature_names:
        for second in feature_names:
            correlation, sample_size = calculate_correlation(data[first], data[second])
            correlations[(first, second)] = correlation
            sample_sizes[(first, second)] = sample_size

    with correlations_path.open("w", encoding="utf-8") as output_file:
        output_file.write("PEARSON CORRELATION MATRIX\n")
        output_file.write("Missing numeric values are excluded pair by pair.\n")
        output_file.write("N/A means insufficient variation or available data.\n\n")
        output_file.write(f"{'Feature':<28}")
        for feature in feature_names:
            output_file.write(f"{feature:>28}")
        output_file.write("\n")

        for first in feature_names:
            output_file.write(f"{first:<28}")
            for second in feature_names:
                correlation = correlations[(first, second)]
                if correlation is None:
                    output_file.write(f"{'N/A':>28}")
                else:
                    output_file.write(f"{correlation:>28.5f}")
            output_file.write("\n")

        output_file.write("\nRECORDS USED FOR EACH PAIR\n")
        for first_index in range(len(feature_names)):
            for second_index in range(first_index + 1, len(feature_names)):
                first = feature_names[first_index]
                second = feature_names[second_index]
                output_file.write(f"{first} vs {second}: {sample_sizes[(first, second)]:,}\n")


def save_scatterplots(data, visuals_path):
    """Save a scatterplot for every pair of the four quantitative features."""
    plot_count = 0

    for first_index in range(len(feature_names)):
        for second_index in range(first_index + 1, len(feature_names)):
            first = feature_names[first_index]
            second = feature_names[second_index]
            x_values = []
            y_values = []

            for index in range(len(data[first])):
                first_value = data[first][index]
                second_value = data[second][index]
                if first_value is not None and second_value is not None:
                    x_values.append(first_value)
                    y_values.append(second_value)

            if len(x_values) == 0:
                print("Skipping plot: no complete records for", first, "and", second)
                continue

            fig, ax = plt.subplots(figsize=(10, 6))
            ax.scatter(x_values, y_values, s=5, alpha=0.12, linewidths=0, rasterized=True)
            ax.set_xlabel(feature_labels[first])
            ax.set_ylabel(feature_labels[second])
            ax.set_title(feature_labels[first] + " vs. " + feature_labels[second])

            # Symmetric log scales show small counts and extreme values, including zeros.
            if first != "npl_citation_percentage":
                ax.set_xscale("symlog", linthresh=1)
            if second != "npl_citation_percentage":
                ax.set_yscale("symlog", linthresh=1)

            ax.grid(True, alpha=0.25)
            ax.text(0.99, 0.02, f"Patents plotted: {len(x_values):,}", transform=ax.transAxes, ha="right")
            fig.tight_layout()
            plot_path = visuals_path / f"{first}_vs_{second}.png"
            fig.savefig(plot_path, dpi=160)
            plt.close(fig)
            plot_count += 1
            print("Saved plot:", plot_path.name)

    return plot_count


def country_sort_key(item):
    """Sort a country/count pair by its patent count."""
    return item[1]


def save_country_plot(country_counts, visuals_path):
    """Show the 20 largest inventor-country categories and the remaining total."""
    countries = []
    missing_country_count = 0
    for country in country_counts:
        if country == "not_provided":
            missing_country_count = country_counts[country]
        else:
            countries.append((country, country_counts[country]))

    countries.sort(key=country_sort_key, reverse=True)
    country_names = []
    patent_counts = []
    other_patents = 0

    for index in range(len(countries)):
        country = countries[index][0]
        count = countries[index][1]
        if index < 20:
            country_names.append(country)
            patent_counts.append(count)
        else:
            other_patents += count

    if other_patents > 0:
        country_names.append("Other countries")
        patent_counts.append(other_patents)
    if missing_country_count > 0:
        country_names.append("Not provided")
        patent_counts.append(missing_country_count)

    country_names.reverse()
    patent_counts.reverse()
    fig, ax = plt.subplots(figsize=(11, 9))
    ax.barh(country_names, patent_counts)
    ax.set_xlabel("Patents with NPL citations")
    ax.set_ylabel("First-listed inventor country")
    ax.set_title("Inventor country distribution (top 20 countries and remaining categories)")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    plot_path = visuals_path / "inventor_country_distribution.png"
    fig.savefig(plot_path, dpi=160)
    plt.close(fig)
    print("Saved plot:", plot_path.name)


def main():
    """Generate summary.txt, correlations.txt, and the required PNG plots."""
    project_path = Path(__file__).resolve().parent
    data_processed_path = project_path / "data_processed"
    visuals_path = project_path / "visuals"
    input_csv_path = data_processed_path / "patents_with_citations.csv"
    summary_path = data_processed_path / "summary.txt"
    correlations_path = data_processed_path / "correlations.txt"

    if not input_csv_path.is_file():
        raise FileNotFoundError("Missing input CSV: " + str(input_csv_path))

    visuals_path.mkdir(exist_ok=True)
    data, country_counts, total_patents = load_data(input_csv_path)
    save_summary(data, country_counts, total_patents, summary_path)
    save_correlations(data, correlations_path)
    scatterplot_count = save_scatterplots(data, visuals_path)
    save_country_plot(country_counts, visuals_path)

    print("\nVISUALIZATION COMPLETE")
    print("Patents analyzed:", total_patents)
    print("Quantitative features:", len(feature_names))
    print("Country categories:", len(country_counts))
    print("Summary:", summary_path)
    print("Correlations:", correlations_path)
    print("Scatterplots:", scatterplot_count)
    print("Country plots:", 1)
    print("Visuals folder:", visuals_path)


if __name__ == "__main__":
    main()
