#### SERX94: Exploratory Data Munging and Visualization
#### Exploring and visualizing USPTO patent Data
#### TODO (author)
#### 10/23/2026

## Basic Questions
**Dataset Author(s):** The author for our dataset is United States Patent and Trademark Office(USPTO)

**Dataset Construction Date:** According to the official U.S. Government Data Catalog, USPTO began publishing this dataset on January 6, 1976, and new patent grant records are released weekly on Tuesdays. I have considered the past one year data which are 53 weeks data from October 21, 2025 to October 20, 2026.

**Dataset Record Count:** The dataset contains 381,723 patent records collected from 53 weekly USPTO Patent Grant Bibliographic XML files, covering October 21, 2025, to October 20, 2026. After excluding 106,237 patents without non-patent literature citations, the final processed dataset contains 275,486 patent records, with a total of 3,523,801 NPL citations.

**Dataset Field Meanings:** 

The original dataset consists of 53 weekly ZIP files downloaded from the United States Patent and Trademark Office (USPTO), covering October 21, 2025, to October 20, 2026. Each ZIP file contains patent grant information and supporting files. For example, the ZIP file `ipgb20261013_wk41.zip` contains three files: `ipgb20261013.xml`, `ipgb20261013rpt.html`, and `ipgb20261013lst.txt`.

The XML file contains the actual patent grant records, including patent titles, patent numbers, inventor information, patent citations, and non-patent literature citations. Each `<us-patent-grant>` element represents one complete patent record. The HTML file provides a summary of the patent grant issue and the TXT file provides a list of patent document numbers and related information. I used the XML files to extract patent information and preserve the original ZIP files in the `data_original` folder without modifying them.

During data processing, it creates two CSV files. The first file is, `extracted_patent_data.csv`, which contains all 381,723 patent records with the following six fields:

- `patent_name`: Represents the title of the patented invention, extracted from the `<invention-title>` element.
- `patent_number`: Represents the unique patent grant number assigned by the USPTO, extracted from the `<publication-reference>` element.
- `patent_place`: Represents the country of the first-listed inventor, extracted from the inventor's address using the `<country>` element.
- `citations`: Contains the complete text of all non-patent literature citations associated with the patent, extracted from the `<nplcit>` and `<othercit>` elements. These references can include research papers, conference publications, books, websites, and other documents. I preseved the citation text without separately extracting its title, authors, DOI, or publication date.
- `inventor_count`: Represents the total number of inventors associated with the patent, calculated by counting the `<inventor>` elements within the patent record.
- `patent_citation_count`: Represents the number of other patents referenced by the current patent, calculated by counting the `<patcit>` elements.

The second file, `patents_with_citations.csv`, is created by removing patents that do not contain any NPL citations. It contains 275,486 patent records and five fields: `patent_name`, `patent_place`, `citations`, `inventor_count`, and `patent_citation_count`. I excludeded `patent_number` from this second CSV because it is not needed for our statistical analysis.

Each row in both CSV files represents one patent. The `citations` field is stored as a JSON list because one patent can contain multiple non-patent literature references. If a field's information is missing, I used `not_provided`. If a patent has no NPL citations, the citation list is empty.

For the statistical analysis and visualizations, Iam using five features: NPL citation count, inventor count, patent citation count, NPL citation percentage, and inventor country. NPL citation count is calculated from the number of entries in the `citations` list. NPL citation percentage represents the proportion of all cited references that are NPL citations, calculated using the NPL citation count and patent citation count.


The exact URL from where I downloaded the files is: https://data.uspto.gov/bulkdata/datasets/ptblxml?fileDataFromDate=2025-10-21&fileDataToDate=2026-10-20

The Data for Data_original can be downloaded from this drivelink since the size is greater than 100MB.
- https://drive.google.com/drive/folders/1TC1MySYOu7z7lpfml0Ll-x08ADV8aU_9?usp=sharing

The processed csv files extracted_patent_data.csv and patents_with_citations.csv are also ~500 each so I uploaded them in the drive please download them from the folder data_processed.

If you want to download them from the browser then:
- go to USPTO open data portal
- register and use biometric or add verification method
- click on data products
- select bulk data directory
- search for Patent Grant Full Text Data in the search tab
- select Patent Grant Bibliographic (Front Page) Text Data - XML
- adjust the dates from 10/21/2025 as start to 10/20/2026 as end
- download all the 61 zip files but which ever r_ is highest keep them as they are the latest revised versions so older versions can be discarded.

**Dataset File Hash(es):** 
The MD5 hashes of the 53 zip files are as follows
swaragreddy@Swarag-Reddy SER_541_Project % md5 data_original/*.zip
MD5 (data_original/ipgb20251021_wk42.zip) = ab1173a94a0aa0f7f89a465e5e56b570
MD5 (data_original/ipgb20251028_wk43.zip) = 5f8a15fc3a5e731409f8af69f3bf5b61
MD5 (data_original/ipgb20251104_wk44.zip) = 4c3355a654b235e76705c283c5d419cb
MD5 (data_original/ipgb20251111_wk45.zip) = 0cf7ed67d408a7aa7834541c065a508e
MD5 (data_original/ipgb20251118_wk46.zip) = 720017b579fde80622c07b6eabb0559e
MD5 (data_original/ipgb20251125_wk47.zip) = 155a47083bc05b92691aab52687c7c19
MD5 (data_original/ipgb20251202_wk48.zip) = 1add6ed41554153d2b2c103b7ad39808
MD5 (data_original/ipgb20251209_wk49.zip) = c0943464b4d2ec8fd5dbf40b2c5cec87
MD5 (data_original/ipgb20251216_wk50.zip) = 349bba6f29296254ce75c12af17e9558
MD5 (data_original/ipgb20251223_wk51_r1.zip) = 960fbca18c8bb1967dc913ced1ef8c56
MD5 (data_original/ipgb20251230_wk52_r2.zip) = 2c7faabf9a67744d3784fee4ee5374eb
MD5 (data_original/ipgb20260106_wk01_r2.zip) = acb14ee66875f0afb8dd951a48affacc
MD5 (data_original/ipgb20260113_wk02_r1.zip) = 8fe2fab7eac6c6ef046765715fce05af
MD5 (data_original/ipgb20260120_wk03.zip) = 0e150d79568085feba68118e6d21aa1e
MD5 (data_original/ipgb20260127_wk04.zip) = 0bad52df302c01cdbb430ae3dbcb063e
MD5 (data_original/ipgb20260203_wk05.zip) = 4a09b82149fe55b95b7642f042ab2f48
MD5 (data_original/ipgb20260210_wk06.zip) = c2bf82583eb23f37b2c30843c2a4a1eb
MD5 (data_original/ipgb20260217_wk07.zip) = 8cbdf9b8fc8eb11f21952f9c414062ae
MD5 (data_original/ipgb20260224_wk08.zip) = 27ab6a4a30f73a18786fdb565e05f993
MD5 (data_original/ipgb20260303_wk09.zip) = be104809871cdcf29fff5dfa3fcfcc17
MD5 (data_original/ipgb20260310_wk10.zip) = 138d31e181477119ac9075da97da27e9
MD5 (data_original/ipgb20260317_wk11.zip) = 7563d014954026effb1b74c63d21008e
MD5 (data_original/ipgb20260324_wk12.zip) = 69080ee13de9b136221f5eea581f2e35
MD5 (data_original/ipgb20260331_wk13.zip) = f9306f8feb119ab1359e1f4dc4104966
MD5 (data_original/ipgb20260407_wk14.zip) = 46655e63e710d31fb3df642cf76d15c5
MD5 (data_original/ipgb20260414_wk15_r1.zip) = 06110b9c15ca31dd66e5f312cc96cac5
MD5 (data_original/ipgb20260421_wk16.zip) = c7b7bf9f85e5c32db3a5cf06e5a58934
MD5 (data_original/ipgb20260428_wk17.zip) = 63f74f8a0de2efd3eec9883db2dfe3ae
MD5 (data_original/ipgb20260505_wk18.zip) = 17463ab389450a3fa8a8a55f72280c10
MD5 (data_original/ipgb20260512_wk19.zip) = 3b2d09d7105679d404ab67ff32767ff0
MD5 (data_original/ipgb20260519_wk20.zip) = dd82bc41055cd8295fa5a87a07b9a273
MD5 (data_original/ipgb20260526_wk21.zip) = 49438a3aac61dc800015ff9bd7c7925b
MD5 (data_original/ipgb20260602_wk22.zip) = 0ff91c72180edc217892454e1b5fb685
MD5 (data_original/ipgb20260609_wk23.zip) = b5ed9b6d9691d8903850fa3ef59bd25e
MD5 (data_original/ipgb20260616_wk24_r1.zip) = bf0f19faca3adba58b719ebaa3260be2
MD5 (data_original/ipgb20260623_wk25.zip) = 351eeaebbfb567689aa1e6a806a2ca47
MD5 (data_original/ipgb20260630_wk26.zip) = 74f28f097fc3a192f553de5aac17a75e
MD5 (data_original/ipgb20260707_wk27.zip) = caedce2e54c81e2cbddaaf491b6f3ca7
MD5 (data_original/ipgb20260714_wk28.zip) = 2b91746766f6ee85fc61f629db4e487f
MD5 (data_original/ipgb20260721_wk29.zip) = 7dfcac8471c3ee5d373ed7c29c3e6223
MD5 (data_original/ipgb20260728_wk30.zip) = 4f2839c51d4a36a413243e3dc8ec5d66
MD5 (data_original/ipgb20260804_wk31.zip) = 04b3d0c9967eeb0c3c7efe99a9ef2ca9
MD5 (data_original/ipgb20260811_wk32.zip) = 9f84218203d2e6de7ccec9fda073a8b7
MD5 (data_original/ipgb20260818_wk33.zip) = 1e87f9bcaf518a830526bb7b39886cbf
MD5 (data_original/ipgb20260825_wk34.zip) = be7f1c57ba0ff56dbcd8874fddecdabb
MD5 (data_original/ipgb20260901_wk35.zip) = 87c94d97659892975f47d395d3cf5d7d
MD5 (data_original/ipgb20260908_wk36.zip) = 66dde94f4a9376cf96879d0264bf78d4
MD5 (data_original/ipgb20260915_wk37.zip) = b106fb0be2d602b06d7558674e19d76b
MD5 (data_original/ipgb20260922_wk38.zip) = 8ba65c79f53805f2b14c33742e11f79f
MD5 (data_original/ipgb20260929_wk39.zip) = 091c94f94a0ab8c152e38bd0ece38bd6
MD5 (data_original/ipgb20261006_wk40.zip) = 51d0175e6597eb6b4891cc14910d467a
MD5 (data_original/ipgb20261013_wk41.zip) = c5a7a55e70132490dfaccc84d21da56f
MD5 (data_original/ipgb20261020_wk42.zip) = 667e81e4bb6ee0701e3f3248b162a055

## Interpretable Records
### Record 1
**Raw Data:** 
Patent D1152836
<us-patent-grant lang="EN" dtd-version="v4.7 2022-02-17" file="USD1152836-20261013.XML" status="PRODUCTION" id="us-patent-grant" country="US" date-produced="20260928" date-publ="20261013">
<us-bibliographic-data-grant>
<publication-reference>
<document-id>
<country>US</country>
<doc-number>D1152836</doc-number>
<kind>S1</kind>
<date>20261013</date>
</document-id>
</publication-reference>
<application-reference appl-type="design">
<document-id>
<country>US</country>
<doc-number>29872118</doc-number>
<date>20230307</date>
</document-id>
</application-reference>
<us-application-series-code>29</us-application-series-code>
<us-term-of-grant>
<length-of-grant>15</length-of-grant>
</us-term-of-grant>
<classification-locarno>
<edition>15</edition>
<main-classification>1004</main-classification>
</classification-locarno>
<classification-national>
<country>US</country>
<main-classification>D10103</main-classification>
<further-classification> D7900</further-classification>
</classification-national>
<invention-title id="ID0EXB">Lid for measuring jug</invention-title>
<us-references-cited>
<us-citation>
<patcit num="00001">
<document-id>
<country>US</country>
<doc-number>D846343</doc-number>
<kind>S</kind>
<name>Samartgis</name>
<date>20190400</date>
</document-id>
</patcit>
<category>cited by examiner</category>
<classification-national><country>US</country><main-classification>D 7900</main-classification></classification-national>
</us-citation>
<us-citation>
<nplcit num="00002">
<othercit>Amazon, https://www.amazon.com/MCIRCO-Measuring-Nesting-Kitchen-BPA-Free/dp/B0BS8ZTQFL Jan. 13, 2023, the 6 Pcs Glass Measuring Cups with Lids Set by M MCIRCO (Year: 2023).</othercit>
</nplcit>
<category>cited by examiner</category>
</us-citation>
</us-references-cited>
<number-of-claims>1</number-of-claims>
<us-exemplary-claim>1</us-exemplary-claim>
<us-field-of-classification-search>
<classification-national>
<country>US</country>
<main-classification>D 7900</main-classification>
</classification-national>
<classification-national>
<country>US</country>
<main-classification>D10103</main-classification>
</classification-national>
<classification-cpc-text>B65D 41/00</classification-cpc-text>
<classification-cpc-text>B65D 41/56</classification-cpc-text>
<classification-cpc-text>B65D 41/565</classification-cpc-text>
</us-field-of-classification-search>
<figures>
<number-of-drawing-sheets>9</number-of-drawing-sheets>
<number-of-figures>9</number-of-figures>
</figures>
<us-parties>
<us-applicants>
<us-applicant sequence="001" app-type="applicant" designation="us-only" applicant-authority-category="assignee">
<addressbook>
<orgname>Shenzhen Hengchanghui Technology Co., Ltd.</orgname>
<address>
<city>Shenzhen</city>
<country>CN</country>
</address>
</addressbook>
<residence>
<country>CN</country>
</residence>
</us-applicant>
</us-applicants>
<inventors>
<inventor sequence="001" designation="us-only">
<addressbook>
<last-name>Luo</last-name>
<first-name>Chutao</first-name>
<address>
<city>Shenzhen</city>
<country>CN</country>
</address>
</addressbook>
</inventor>
</inventors>
<agents>
<agent sequence="01" rep-type="attorney">
<addressbook>
<orgname>Westbridge IP LLC</orgname>
<address>
<country>unknown</country>
</address>
</addressbook>
</agent>
</agents>
</us-parties>
<assignees>
<assignee>
<addressbook>
<orgname>Shenzhen Hengchanghui Technology Co., Ltd.</orgname>
<role>03</role>
<address>
<city>Shenzhen</city>
<country>CN</country>
</address>
</addressbook>
</assignee>
</assignees>
<examiners>
<primary-examiner>
<last-name>Herbermann</last-name>
<first-name>Erich G</first-name>
<department>2917</department>
</primary-examiner>
</examiners>
</us-bibliographic-data-grant>
</us-patent-grant>

Interpretation:** 
Here each tag contains what each value represents and its attributes if it is enclosed by some other tag. For example every patent has an opening tag such as `<us-patent-grant lang="EN" dtd-version="v4.7 2022-02-17" file="USD1152836-20261013.XML" status="PRODUCTION" id="us-patent-grant" country="US" date-produced="20260928" date-publ="20261013">` and a closing tag `</us-patent-grant>` which encloses a single patent and has one patent grant's information. Here the attributes in the opening tag provide information like language, XML version, file name, status, country, date produced and date published. In this example the patent was produced on September 28, 2026 and published on October 13, 2026. After that there is `<us-bibliographic-data-grant>` which contains the information related to the patent.

At the beginning of the patent information there is `<publication-reference>` followed by its closing tag `</publication-reference>` which contains information about the published patent such as the document number, country, kind of publication and publication date. In this example the patent number is D1152836, the country is US, the kind is S1 which represents a design patent grant and the date of publication is October 13, 2026.

After that there is `<application-reference>` followed by its closing tag `</application-reference>` which contains information about the original patent application. Here `appl-type="design"` indicates that it is a design patent application. It has a document number 29872118, country US and the application filing date March 7, 2023. After that there is `<us-application-series-code>` which contains the application series code which is 29 in this case. Then there is `<us-term-of-grant>` which contains `<length-of-grant>` and its value is 15, which represents the grant term of 15 years for this design patent.

After that there is `<classification-locarno>` which describes the classification of a patented design. The USPTO uses classification codes to group patents based on the type of product or invention. Here the edition is 15 and the main classification is 1004, which belongs to the international classification system for industrial designs. After that there is `<classification-national>` which contains the country and the classification codes used in the US. In this example the country is US, the main classification is D10103 and the further classification is D7900. These codes are used to classify the design under different categories. After that there is `<invention-title>` which contains the actual name of the invention, which is "Lid for measuring jug" in this patent. The `id` attribute is used to identify that element in the XML.

After that there is `<us-references-cited>` which is an important part of the project because it contains all the references associated with the patent. Inside this there is `<us-citation>` which represents one citation, and there can be multiple `<us-citation>` tags depending on the number of references. There are mainly two types of citations considered in this project, which are patent citations and non-patent literature citations.

In this example the first citation has `<patcit num="00001">` which represents a patent reference. Inside this there is `<document-id>` which contains the details of another patent being referenced. Here the country is US, document number is D846343, kind is S, name is Samartgis and the date value is 20190400. The `<category>` tag shows "cited by examiner", which means this reference was cited by the patent examiner. After that there is `<classification-national>` which contains the classification information of the referenced patent, and the main classification is D7900.

The second citation has `<nplcit num="00002">` which represents a non-patent literature citation. Instead of another patent number, there is `<othercit>` which stores the actual citation information as text. In this example the citation is an Amazon product listing for a glass measuring cups set with lids, along with its URL, the date January 13, 2023 and the year 2023. This shows that non-patent literature citations are not always research publications and can also include product listings, websites and other information. This citation is also marked as "cited by examiner". For data processing, the complete text inside `<othercit>` is extracted without separating the DOI, date or publication name. Here the patent contains one patent citation and one NPL citation.

After that there is `<number-of-claims>` which contains the number of claims in the patent. In this example the value is 1. Then there is `<us-exemplary-claim>` which has the value 1, which identifies the exemplary claim. After that there is `<us-field-of-classification-search>` which contains the different classifications used while searching for related patent information. It includes national classification codes such as D7900 and D10103. After that there are CPC classification codes such as B65D 41/00, B65D 41/56 and B65D 41/565. These codes are related to the classification areas considered during the patent examination.

After that there is `<figures>` which contains the information about the drawings related to the patent. Here `<number-of-drawing-sheets>` has the value 9 and `<number-of-figures>` also has the value 9. This means the patent record indicates 9 drawing sheets and 9 figures.

After that there is `<us-parties>` which contains the information about the different people and organizations involved in the patent. Inside this there is `<us-applicants>` which contains the applicant details. In this example the applicant is Shenzhen Hengchanghui Technology Co., Ltd. from Shenzhen, China. The `<us-applicant>` tag also has attributes such as sequence, application type, designation and applicant authority category. Here the sequence is 001, the application type is applicant and the applicant authority category is assignee. These provide additional information about the applicant and their role in the patent. After that there is `<addressbook>` which contains the organization name and address, while `<residence>` contains the country of residence, which is CN in this case.

After that there is `<inventors>` which contains the information about the inventors associated with the patent. Each inventor is represented using an `<inventor>` tag. In this example there is only one inventor with sequence 001, whose first name is Chutao and last name is Luo. The inventor's address contains the city Shenzhen and country CN, which represents China. For data processing, the country of the first-listed inventor is extracted as `patent_place` and the number of `<inventor>` tags is counted to calculate `inventor_count`. In this case the first inventor's country is China and the inventor count is 1.

After that there is `<agents>` which contains the information about the agents or attorneys representing the patent application. Here there is one agent with sequence 01 and the organization name is Westbridge IP LLC. The agent has `rep-type="attorney"` and the country is given as unknown in the XML. The `<agent>` tag contains attributes such as sequence and representative type. These are related to the representation of the applicant during the patent process.

After the `<us-parties>` section there is `<assignees>` which contains the information about the person or organization to which the patent rights are assigned. In this example the assignee is Shenzhen Hengchanghui Technology Co., Ltd. located in Shenzhen, China. The `<role>` tag contains the value 03, which is a code describing the assignee's role. The `<addressbook>` contains the organization name, role and address information.

After that there is `<examiners>` which contains the information about the patent examiners. Here `<primary-examiner>` contains the primary examiner's name and department. The primary examiner for this patent is Erich G Herbermann from department 2917. This is the person listed as the primary examiner for this patent record.

Finally, the tags `</examiners>`, `</us-bibliographic-data-grant>` and `</us-patent-grant>` close their respective sections and end the complete patent record.

From this record it can be understood that each patent contains its own information enclosed inside the `<us-patent-grant>` tag. Different sections contain information such as publication details, application details, classifications, inventors, applicants, agents, assignees, examiners and citations. For this project the patent name, patent number, first inventor's country, number of inventors, number of patent references and complete NPL citation texts are extracted using their respective XML tags. This particular patent has one inventor, one patent citation and one NPL citation. The NPL citation is related to a glass measuring cups product, which is similar to the subject of the patent. The extracted information matches the values given in this record.

For statistical analysis the inventor count is 1, patent citation count is 1 and NPL citation count is 1. The NPL citation percentage is calculated as 1 divided by the total 2 references multiplied by 100, which gives 50%.
### Record 2
**Raw Data:** 

Patent D1153644

<us-patent-grant lang="EN" dtd-version="v4.7 2022-02-17" file="USD1153644-20261013.XML" status="PRODUCTION" id="us-patent-grant" country="US" date-produced="20260929" date-publ="20261013">
<us-bibliographic-data-grant>
<publication-reference>
<document-id>
<country>US</country>
<doc-number>D1153644</doc-number>
<kind>S1</kind>
<date>20261013</date>
</document-id>
</publication-reference>
<application-reference appl-type="design">
<document-id>
<country>US</country>
<doc-number>29991901</doc-number>
<date>20250304</date>
</document-id>
</application-reference>
<us-application-series-code>29</us-application-series-code>
<us-term-of-grant>
<length-of-grant>15</length-of-grant>
</us-term-of-grant>
<classification-locarno>
<edition>15</edition>
<main-classification>2303</main-classification>
</classification-locarno>
<classification-national>
<country>US</country>
<main-classification>D23387</main-classification>
</classification-national>
<invention-title id="ID0EXB">Vent deflector</invention-title>
<us-references-cited>
<us-citation>
<patcit num="00001">
<document-id>
<country>US</country>
<doc-number>D1045060</doc-number>
<kind>S</kind>
<name>Carter</name>
<date>20241000</date>
</document-id>
</patcit>
<category>cited by examiner</category>
<classification-national><country>US</country><main-classification>D23393</main-classification></classification-national>
</us-citation>
<us-citation>
<patcit num="00002">
<document-id>
<country>US</country>
<doc-number>D1115000</doc-number>
<kind>S</kind>
<name>Abbott</name>
<date>20260200</date>
</document-id>
</patcit>
<category>cited by examiner</category>
<classification-national><country>US</country><main-classification>D23393</main-classification></classification-national>
</us-citation>
<us-citation>
<nplcit num="00003">
<othercit>AirrowFlow Sideways Floor Wall Air Vent Deflector for Under Furniture; Posted Apr. 28, 2026; https://www.ebay.com/itm/298250203607 (Year: 2026).</othercit>
</nplcit>
<category>cited by examiner</category>
</us-citation>
</us-references-cited>
<number-of-claims>1</number-of-claims>
<us-exemplary-claim>1</us-exemplary-claim>
<us-field-of-classification-search>
<classification-national>
<country>US</country>
<main-classification>D23314</main-classification>
</classification-national>
<classification-national>
<country>US</country>
<main-classification>D23354</main-classification>
</classification-national>
<classification-national>
<country>US</country>
<main-classification>D23386-389</main-classification>
<additional-info>unstructured</additional-info>
</classification-national>
<classification-national>
<country>US</country>
<main-classification>D23391-393</main-classification>
<additional-info>unstructured</additional-info>
</classification-national>
<classification-national>
<country>US</country>
<main-classification>D23499</main-classification>
</classification-national>
<classification-cpc-text>F24F 13/082</classification-cpc-text>
<classification-cpc-text>F24F 13/081</classification-cpc-text>
<classification-cpc-text>F24F 2013/088</classification-cpc-text>
<classification-cpc-text>F24F 13/08</classification-cpc-text>
<classification-cpc-text>F24F 13/084</classification-cpc-text>
</us-field-of-classification-search>
<figures>
<number-of-drawing-sheets>11</number-of-drawing-sheets>
<number-of-figures>11</number-of-figures>
</figures>
<us-parties>
<us-applicants>
<us-applicant sequence="001" app-type="applicant" designation="us-only" applicant-authority-category="obligated-assignee">
<addressbook>
<orgname>1 15267544 Canada Inc.</orgname>
<address>
<city>Markham</city>
<country>CA</country>
</address>
</addressbook>
<residence>
<country>CA</country>
</residence>
</us-applicant>
</us-applicants>
<inventors>
<inventor sequence="001" designation="us-only">
<addressbook>
<last-name>Lee</last-name>
<first-name>Chung U</first-name>
<address>
<city>North York</city>
<country>CA</country>
</address>
</addressbook>
</inventor>
<inventor sequence="002" designation="us-only">
<addressbook>
<last-name>Wong</last-name>
<first-name>Simon</first-name>
<address>
<city>Markham</city>
<country>CA</country>
</address>
</addressbook>
</inventor>
</inventors>
<agents>
<agent sequence="01" rep-type="attorney">
<addressbook>
<orgname>HOLBECHE LAW</orgname>
<address>
<country>unknown</country>
</address>
</addressbook>
</agent>
<agent sequence="02" rep-type="attorney">
<addressbook>
<last-name>Holbeche</last-name>
<first-name>Kevin Edward</first-name>
<address>
<country>unknown</country>
</address>
</addressbook>
</agent>
</agents>
</us-parties>
<assignees>
<assignee>
<addressbook>
<orgname>15267544 Canada Inc.</orgname>
<role>03</role>
<address>
<city>Markham</city>
<country>CA</country>
</address>
</addressbook>
</assignee>
</assignees>
<examiners>
<primary-examiner>
<last-name>Ulsh</last-name>
<first-name>George J</first-name>
<department>2974</department>
</primary-examiner>
<assistant-examiner>
<last-name>Mckay</last-name>
<first-name>Andrea Marie</first-name>
</assistant-examiner>
</examiners>
</us-bibliographic-data-grant>
</us-patent-grant>

**Interpretation:** 
Here each tag contains what each value represents and its attributes if it is enclosed by some other tag. For example every patent has an opening tag such as `<us-patent-grant lang="EN" dtd-version="v4.7 2022-02-17" file="USD1153644-20261013.XML" status="PRODUCTION" id="us-patent-grant" country="US" date-produced="20260929" date-publ="20261013">` and a closing tag `</us-patent-grant>` which encloses a single patent and has one patent grant's information. Here the attributes in the opening tag provide information like language, XML version, file name, status, country, date produced and date published. In this example the patent was produced on September 29, 2026 and published on October 13, 2026. After that there is `<us-bibliographic-data-grant>` which contains the information related to the patent.

At the beginning of the patent information there is `<publication-reference>` followed by its closing tag `</publication-reference>` which contains information about the published patent such as the document number, country, kind of publication and publication date. In this example the patent number is D1153644, the country is US, the kind is S1 which represents a design patent grant and the publication date is October 13, 2026.

After that there is `<application-reference>` followed by its closing tag `</application-reference>` which contains information about the original patent application. Here `appl-type="design"` indicates that it is a design patent application. It has a document number 29991901, country US and the application filing date March 4, 2025. After that there is `<us-application-series-code>` which contains the application series code which is 29 in this case. Then there is `<us-term-of-grant>` which contains `<length-of-grant>` and its value is 15, which represents the grant term of 15 years for this design patent.

After that there is `<classification-locarno>` which describes the classification of a patented design. The USPTO uses classification codes to group patents based on the type of product or invention. Here the edition is 15 and the main classification is 2303, which belongs to the international classification system for industrial designs. After that there is `<classification-national>` which contains the country and the classification codes used in the US. In this example the country is US and the main classification is D23387. This code is used to classify the design under a particular category. After that there is `<invention-title>` which contains the actual name of the invention, which is "Vent deflector" in this patent. The `id` attribute is used to identify that element in the XML.

After that there is `<us-references-cited>` which is an important part of the project because it contains all the references associated with the patent. Inside this there is `<us-citation>` which represents one citation, and there can be multiple `<us-citation>` tags depending on the number of references. There are mainly two types of citations considered in this project, which are patent citations and non-patent literature citations.

In this example the first citation has `<patcit num="00001">` which represents a patent reference. Inside this there is `<document-id>` which contains the details of another patent being referenced. Here the country is US, document number is D1045060, kind is S, name is Carter and the date value is 20241000. The `<category>` tag shows "cited by examiner", which means this reference was cited by the patent examiner. After that there is `<classification-national>` which contains the classification information of the referenced patent, and the main classification is D23393.

The second citation also has `<patcit>` but with `num="00002"`, which means it is another patent reference. Here the country is US, document number is D1115000, kind is S, name is Abbott and the date value is 20260200. This citation is also marked as "cited by examiner" and its national classification is D23393. These two `<patcit>` tags show that this patent has two references to other patents.

The third citation has `<nplcit num="00003">` which represents a non-patent literature citation. Instead of another patent number, there is `<othercit>` which stores the actual citation information as text. In this example the citation is an eBay product listing for "AirrowFlow Sideways Floor Wall Air Vent Deflector for Under Furniture", along with its URL and the posted date April 28, 2026. The citation also contains the year 2026. This shows that non-patent literature citations are not always research publications and can also include product listings, websites and other information. This citation is also marked as "cited by examiner". For data processing, the complete text inside `<othercit>` is extracted without separating the DOI, date or publication name. Here the patent contains two patent citations and one NPL citation.

After that there is `<number-of-claims>` which contains the number of claims in the patent. In this example the value is 1. Then there is `<us-exemplary-claim>` which has the value 1, which identifies the exemplary claim. After that there is `<us-field-of-classification-search>` which contains the different classifications used while searching for related patent information. It includes national classification codes such as D23314, D23354, D23386-389, D23391-393 and D23499. Some of these classifications also contain `<additional-info>` with the value "unstructured", which provides additional information about those classification entries. After that there are CPC classification codes such as F24F 13/082, F24F 13/081, F24F 2013/088, F24F 13/08 and F24F 13/084. These codes represent the different classification areas considered during the patent examination.

After that there is `<figures>` which contains the information about the drawings related to the patent. Here `<number-of-drawing-sheets>` has the value 11 and `<number-of-figures>` also has the value 11. This means the patent record indicates 11 drawing sheets and 11 figures.

After that there is `<us-parties>` which contains the information about the different people and organizations involved in the patent. Inside this there is `<us-applicants>` which contains the applicant details. In this example the applicant organization is given as "1 15267544 Canada Inc." and its location is Markham, Canada. The `<us-applicant>` tag also has attributes such as sequence, application type, designation and applicant authority category. Here the sequence is 001, the application type is applicant and the applicant authority category is obligated-assignee. These provide additional information about the applicant and their role in the patent. After that there is `<addressbook>` which contains the organization name and address, while `<residence>` contains the country of residence, which is CA in this case.

After that there is `<inventors>` which contains the information about the inventors associated with the patent. Each inventor is represented using an `<inventor>` tag. In this example there are two inventors. The first inventor has sequence 001, whose first name is Chung U and last name is Lee. The inventor's address contains the city North York and country CA, which represents Canada. The second inventor has sequence 002, whose first name is Simon and last name is Wong. His address contains the city Markham and country CA. For data processing, the country of the first-listed inventor is extracted as `patent_place` and the number of `<inventor>` tags is counted to calculate `inventor_count`. In this case the first inventor's country is Canada and the inventor count is 2.

After that there is `<agents>` which contains the information about the agents or attorneys representing the patent application. In this example there are two agents. The first agent has sequence 01 and the organization name is HOLBECHE LAW. The second agent has sequence 02 and contains the name Kevin Edward Holbeche. Both agents have `rep-type="attorney"` and their country is given as unknown in the XML. The `<agent>` tag contains attributes such as sequence and representative type. These are related to the representation of the applicant during the patent process.

After the `<us-parties>` section there is `<assignees>` which contains the information about the person or organization to which the patent rights are assigned. In this example the assignee is 15267544 Canada Inc. located in Markham, Canada. The `<role>` tag contains the value 03, which is a code describing the assignee's role. The `<addressbook>` contains the organization name, role and address information.

After that there is `<examiners>` which contains the information about the patent examiners. Here `<primary-examiner>` contains the primary examiner's name and department. The primary examiner for this patent is George J Ulsh from department 2974. After that there is `<assistant-examiner>` which contains the information about the assistant examiner. In this case the assistant examiner is Andrea Marie Mckay. This means the patent record contains information about both the primary examiner and the assistant examiner involved in examining the patent.

Finally, the tags `</examiners>`, `</us-bibliographic-data-grant>` and `</us-patent-grant>` close their respective sections and end the complete patent record.

From this record it can be understood that each patent contains its own information enclosed inside the `<us-patent-grant>` tag. Different sections contain information such as publication details, application details, classifications, inventors, applicants, agents, assignees, examiners and citations. For this project the patent name, patent number, first inventor's country, number of inventors, number of patent references and complete NPL citation texts are extracted using their respective XML tags. This particular patent has two inventors, two patent citations and one NPL citation. The NPL citation is related to an air vent deflector product, which is similar to the subject of the patent. The extracted information matches the values given in this record.

For statistical analysis the inventor count is 2, patent citation count is 2 and NPL citation count is 1. The NPL citation percentage is calculated as 1 divided by the total 3 references multiplied by 100, which gives approximately 33.33%.

## Background Domain Knowledge


The background domain knowledge required for this is understanding that first when we have an invention and we want to get the rights on the idea we need to register that idea somewhere and have some proof that no other person got this idea or invention before us so this is where patents come into play. But when we want to get this patent everyone has to verify that this is actually a new idea and never been generated before so we have organizations that verify our claim and USPTO is one among those which is in United states and several other countries have different organizations and all of them will be up to date with information across different organizations. And for this person or an organization must apply to these patent publishing organizations which verify their claim and decide wether to publish or not. Before applying they must disclose where all the knowledge that they had used to get to that idea the knowledge might be from other patents or publications. This knowledge helps us to get an idea about the data that we are analyzing.

According to the USPTO, there are mainly three types of patents which are utility patents, design patents and plant patents. Utility patents are for new or improved useful inventions, design patents are for the appearance or design of a product and plant patents are for new varieties of plants. To get a patent the invention should be new, useful, not obvious and should have a clear explanation about how it works. Before applying for a patent, the applicant can search for similar inventions that are already available to the public. After submitting the application, it is assigned to a patent examiner who checks whether the invention satisfies the legal requirements. If the application satisfies these requirements and the required fees are paid, the patent can be granted. This information is explained in the USPTO Patent Essentials and How to Apply for a Patent resources.

According to the OECD, the knowledge related to an invention can come from already existing patents, scientific research publications and several other sources. Patent documents can contain references to other patents and also non-patent literature which is called NPL. Non-patent literature can include scientific research papers, conference proceedings, technical standards, trade journals and other publications. These references can help to understand the relationship between scientific research and technological inventions. The OECD also explains that not every NPL citation represents scientific research and that citation information might sometimes be incomplete or inconsistent. This is important for the dataset because the number of patent citations and NPL citations can be used to understand how different patents reference existing knowledge. It also helps to compare different patents based on the number of inventors, their countries and the percentage of NPL citations associated with each patent.

resources You can use to get more information for gaining better understanding of the background knowledge:
USPTO Patent Essentials: https://www.uspto.gov/patents/basics/essentials
USPTO applying for patents: https://www.uspto.gov/patents/basics/apply
OECD Science and new technology development: https://www.oecd.org/en/topics/science-technology-and-innovation.html

## Dataset Generality
The dataset is collected from the United States Patent and Trademark Office (USPTO), which is an official government organization under the United States Department of Commerce. The USPTO is responsible for examining patent applications and granting patents to inventions that satisfy the required conditions. The information published by the USPTO is legitimate because these are actual patent records issued by the organization and not randomly generated information. The USPTO publishes patent grant information every week and also provides documentation explaining the XML structure of these records.

The dataset is also related to real-world applications because patents are granted for inventions and designs that can be used in different fields such as technology, medicine, manufacturing and everyday products. Some patented technologies can also be developed into commercial products through companies and research organizations. For example, the two patent records considered earlier are related to a measuring jug lid and a vent deflector, which are products related to everyday usage. This shows how the patent data contains information about actual inventions and product designs. However, having a patent does not necessarily mean the product has already been manufactured or sold in the market.

The original dataset contains 381,723 patent records from 53 weeks, out of which 275,486 patents containing NPL citations are considered for analysis. The dataset also contains inventors from different countries and different numbers of citations. This makes the data useful for understanding the variation in patent activity. However, the dataset only contains patents granted by the USPTO during one year and patents without NPL citations are excluded. Because of this, the results cannot represent all patents and inventions across the world.

## Data Transformations
### Transformation 1
**Description:** 
The first transformation I have done is to extract the required information from all the XML files into a CSV file called extracted_patent_data.csv. This CSV contains six selected fields which are patent_name, patent_number, patent_place, citations, inventor_count and patent_citation_count. Each row represents a single patent and each column represents the selected information extracted from the XML tags. The original ZIP files remain unchanged.

**Soundness Justification:** 
The original data source is not modified because the required information is extracted by identifying the corresponding XML tags and collecting the values inside them. Some fields such as inventor_count and patent_citation_count are calculated by counting their respective tags, and the citations are stored as a list. This transformation is done to make the required information easier to access and analyze without modifying the original XML files. The extracted information was also validated against the original XML records to check its correctness.

### Transformation 2
**Description:** 
The second transformation is to collect the 5 required informations from each patent which are patent_name, patent_place, citations, inventor_count and patent_citation_count. These are selected from the extracted_patent_data.csv file. After that the patents which do not contain any NPL citations are removed because the analysis is focused on patents containing NPL citations. This reduces the number of patents from 381,723 to 275,486 and the filtered data is stored in a new CSV file called patents_with_citations.csv.

**Soundness Justification:** 
This transformation is done to collect only the required information for the analysis and remove the records which do not contain NPL citations. The values of the selected fields are not modified during this filtering process. The original extracted data is also stored separately so that the information from the first CSV is not lost. This makes it easier to perform the analysis on patents containing NPL citations while keeping the data consistent with the original source.




## Visualizations
### Visual 1: citation_count_vs_inventor_count
**Analysis:** This graph shows the relationship between the number of inventors and NPL citations. The correlation is 0.06187, which indicates a very weak positive relationship. This means having more inventors does not necessarily mean having more NPL citations.
### Visual 2: citation_count_vs_patent_citation_count
**Analysis:** This graph shows the relationship between NPL citations and patent citations. The correlation is 0.53510, which indicates a moderate positive relationship. This is the highest correlation found in the analysis and shows that patents with more NPL citations also tend to reference more existing patents.
### Visual 3: citation_count_vs_npl_citation_percentage
**Analysis:** This graph shows the relationship between NPL citation count and NPL citation percentage. The correlation is 0.21811, which indicates a weak positive relationship. This means having more NPL citations does not always result in a higher NPL percentage because it also depends on the number of patent citations.
### Visual 4: inventor_count_vs_patent_citation_count
**Analysis:** This graph shows the relationship between the number of inventors and patent citations. The correlation is 0.06161, which indicates a very weak positive relationship. This shows that the number of inventors has very little linear relationship with the number of patents being referenced.
### Visual 5: inventor_count_vs_npl_citation_percentage
**Analysis:** This graph shows the relationship between inventor count and NPL citation percentage. The correlation is 0.08782, which indicates a very weak positive relationship. This means the number of inventors does not have a strong linear relationship with the percentage of NPL citations.
### Visual 6: patent_citation_count_vs_npl_citation_percentage
**Analysis:** This graph shows the relationship between patent citation count and NPL citation percentage. The correlation is -0.08791, which indicates a very weak negative relationship. This means patents with more patent citations tend to have a slightly lower NPL citation percentage, but the relationship is very weak.
### Visual 7: inventor_country_distribution
**Analysis:**This graph shows the number of patents based on the country of the first-listed inventor. The United States has the highest number of patents with 105,994, followed by China with 41,144 and Japan with 31,681. This shows that the distribution of patents is not equal across different countries in the selected dataset.


