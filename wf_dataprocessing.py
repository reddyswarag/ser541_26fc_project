"""Swarag Reddy Battu"""
import csv
import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import wf_dataprocessing_get_patents_with_citations


def get_text(xml_element):
    if xml_element is None:
        return "not_provided"

    complete_text = ""
    for text_part in xml_element.itertext():
        complete_text += text_part

    if complete_text.strip() == "":
        return "not_provided"

    return complete_text


def extract_one_patent(curr_patent_record):
    patent_xml = "".join(curr_patent_record)
    patent_obj = ET.fromstring(patent_xml)
    patent_info = patent_obj.find("./us-bibliographic-data-grant")

    patent_name = "not_provided"
    patent_number = "not_provided"
    patent_place = "not_provided"
    inventor_count = "not_provided"
    patent_citation_count = "not_provided"
    citations = []

    if patent_info is not None:
        patent_name = get_text(patent_info.find("./invention-title"))
        patent_number = get_text(patent_info.find("./publication-reference/document-id/doc-number"))

        inventors_element = patent_info.find("./us-parties/inventors")
        if inventors_element is None:
            inventors_element = patent_info.find("./parties/inventors")

        if inventors_element is not None:
            inventor_count = 0
            for inventor in inventors_element.findall("./inventor"):
                inventor_count += 1

                if inventor_count == 1:
                    country_element = inventor.find("./addressbook/address/country")
                    if country_element is None:
                        country_element = inventor.find("./address/country")
                    patent_place = get_text(country_element)

        references_element = patent_info.find("./us-references-cited")
        if references_element is not None:
            patent_citation_count = 0

            for citation_element in references_element.findall("./us-citation"):
                patent_reference = citation_element.find("./patcit")
                if patent_reference is not None:
                    patent_citation_count += 1

                npl_reference = citation_element.find("./nplcit")
                if npl_reference is not None:
                    othercit_element = npl_reference.find("./othercit")
                    citation_text = get_text(othercit_element)
                    citations.append(citation_text)

    extracted_row = {
        "patent_name": patent_name,
        "patent_number": patent_number,
        "patent_place": patent_place,
        "citations": json.dumps(citations, ensure_ascii=False),
        "inventor_count": inventor_count,
        "patent_citation_count": patent_citation_count,
    }

    return extracted_row


def main():
    """Process every ZIP, write every patent, then create the filtered CSV."""
    project_path = Path(__file__).resolve().parent
    data_path = project_path / "data_original"
    data_processed_path = project_path / "data_processed"
    output_csv_path = data_processed_path / "extracted_patent_data.csv"
    temporary_csv_path = data_processed_path / "extracted_patent_data.tmp"

    if not data_path.is_dir():
        # print(data_path)
        raise FileNotFoundError("data_original folder not found")

    data_zip_path = []
    for current_zip_file in data_path.iterdir():
        # print(current_zip_file)
        if current_zip_file.is_file() and current_zip_file.suffix.lower() == ".zip":
            data_zip_path.append(current_zip_file)

    # print(len(data_zip_path))
    data_zip_path.sort()

    if len(data_zip_path) == 0:
        raise FileNotFoundError("No ZIP files found in data_original")

    data_processed_path.mkdir(exist_ok=True)
    csv_columns = [
        "patent_name",
        "patent_number",
        "patent_place",
        "citations",
        "inventor_count",
        "patent_citation_count",
    ]
    total_patents = 0
    total_npl_citations = 0
    patents_without_citations = 0
    seen_patent_numbers = set()

    with temporary_csv_path.open("w", encoding="utf-8", newline="") as output_csv:
        csv_writer = csv.DictWriter(output_csv, fieldnames=csv_columns)
        csv_writer.writeheader()

        for current_zip_file in data_zip_path:
            print("Processing ZIP file:", current_zip_file.name)
            zip_patent_count = 0
            xml_file_count = 0

            with zipfile.ZipFile(current_zip_file, "r") as open_zip_obj:
                open_zip_file_names = open_zip_obj.namelist()

                for curr in open_zip_file_names:
                    if curr.lower().endswith(".xml"):
                        xml_file_count += 1

                        with open_zip_obj.open(curr) as curr_xml:
                            curr_patent_record = []
                            inside_patent_record = False

                            for xml_curr_line in curr_xml:
                                xml_curr_line = xml_curr_line.decode("utf-8")

                                if "<us-patent-grant " in xml_curr_line:
                                    if inside_patent_record:
                                        raise ValueError("Previous patent record has no end tag: " + curr)
                                    curr_patent_record = []
                                    inside_patent_record = True

                                if inside_patent_record:
                                    curr_patent_record.append(xml_curr_line)

                                if "</us-patent-grant>" in xml_curr_line:
                                    if not inside_patent_record:
                                        raise ValueError("Patent end tag has no start tag: " + curr)

                                    extracted_row = extract_one_patent(curr_patent_record)
                                    patent_number = extracted_row["patent_number"]

                                    if patent_number != "not_provided":
                                        if patent_number in seen_patent_numbers:
                                            raise ValueError("Duplicate patent number: " + patent_number)
                                        seen_patent_numbers.add(patent_number)

                                    csv_writer.writerow(extracted_row)
                                    total_patents += 1
                                    zip_patent_count += 1

                                    citations = json.loads(extracted_row["citations"])
                                    total_npl_citations += len(citations)
                                    if len(citations) == 0:
                                        patents_without_citations += 1

                                    curr_patent_record = []
                                    inside_patent_record = False

                            if inside_patent_record:
                                raise ValueError("Incomplete patent record in " + curr)

            if xml_file_count == 0 or zip_patent_count == 0:
                raise ValueError("No patent records found in " + current_zip_file.name)

            print("Patents extracted from ZIP:", zip_patent_count)

    temporary_csv_path.replace(output_csv_path)

    print("\nDATA EXTRACTION COMPLETE")
    print("ZIP files processed:", len(data_zip_path))
    print("Patent records:", total_patents)
    print("Total NPL citations:", total_npl_citations)
    print("Patents without NPL citations:", patents_without_citations)
    print("CSV saved to:", output_csv_path)

    wf_dataprocessing_get_patents_with_citations.main()


if __name__ == "__main__":
    main()
