"""Swarag Reddy Battu"""
import csv
import json
from pathlib import Path


def main():
    """Read the extracted CSV and write the five selected columns."""
    data_processed_path = Path(__file__).resolve().parent / "data_processed"
    input_csv_path = data_processed_path / "extracted_patent_data.csv"
    output_csv_path = data_processed_path / "patents_with_citations.csv"
    temporary_csv_path = data_processed_path / "patents_with_citations.tmp"

    csv.field_size_limit(100_000_000)
    csv_columns = ["patent_name", "patent_place", "citations", "inventor_count", "patent_citation_count"]
    total_patents = 0
    patents_with_citations = 0
    patents_without_citations = 0

    with input_csv_path.open("r", encoding="utf-8", newline="") as input_csv:
        with temporary_csv_path.open("w", encoding="utf-8", newline="") as output_csv:
            csv_reader = csv.DictReader(input_csv)
            csv_writer = csv.DictWriter(output_csv, fieldnames=csv_columns)
            csv_writer.writeheader()

            for row in csv_reader:
                total_patents += 1
                citations = json.loads(row["citations"])

                if not isinstance(citations, list):
                    raise ValueError("Citations are not a list for patent: " + row["patent_number"])

                if len(citations) > 0:
                    filtered_row = {}
                    for column in csv_columns:
                        filtered_row[column] = row[column]
                    csv_writer.writerow(filtered_row)
                    patents_with_citations += 1
                else:
                    patents_without_citations += 1

    temporary_csv_path.replace(output_csv_path)

    print("\nDATA FILTERING COMPLETE")
    print("Original patents:", total_patents)
    print("Patents with citations:", patents_with_citations)
    print("Patents without citations:", patents_without_citations)
    print("CSV saved to:", output_csv_path)


if __name__ == "__main__":
    main()
