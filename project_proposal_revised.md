#### SER594: Project Proposal (MS4 Revised)
#### Project Title: Beyond Publications: From Research to Patents
#### Anonymous
#### 10/30/2026

Keywords: Knowledge Discovery, Patent Citations, Non-Patent Literature.

### Description:

The idea of this project is to analyze patent records and their citations to find interesting patterns and relationships. Initially, I wanted to study research publications, patents, institutions, locations, and different STEM fields together. However, matching publications with patents would require additional verification and access to different data sources, some of which have approval delays and download restrictions. I decided that this would be difficult to complete within one semester.

Because of this, I decided to focus on granted patents from the United States Patent and Trademark Office (USPTO). The USPTO provides structured XML records containing patent titles, inventor information, previous patent references, and non-patent literature (NPL) citations, which allows me to analyze these relationships directly.

I discussed the dataset size and time period with Professor Acuña. Since the dataset is very large, he agreed that one year of patent data, from October 21, 2025, to October 20, 2026, would be sufficient for my project. I downloaded and processed 53 weekly ZIP files containing 381,723 granted patents and 3,523,801 NPL citation entries. Among these patents, 275,486 have at least one NPL citation and 106,237 have none.

NPL citations include research publications, websites, manuals, and other non-patent documents, so I am not considering every NPL citation as a research paper. I have completed the data extraction, summary statistics, correlations, and visualizations. In the next stage, I plan to use machine learning to predict the number of NPL citations based on the information available in each patent.


The questions which I would be asking are :

- Is there any relation between the number of earlier patents cited by a patent and the number of NPL citations in it?
- Is there any relation between the number of inventors and the number of NPL citations?
- Do patents with different titles or first-listed inventor countries have different citation patterns?
- Can I use the features available in a patent to predict its NPL citation count?
- How reliable are the results when I include patents with zero NPL citations and consider the limitations of the dataset?

### Intellectual Merit:
- The intellectual merit of this project is to discover new patterns and relationships among the patents granted during the past one year. I extracted patent information and NPL citations from USPTO XML files and created a structured dataset. Using this data, I want to find relationships between NPL citations, previous patent citations, inventor counts, patent titles and countries.

- From my exploratory analysis, I found a positive Pearson correlation of about 0.535 between NPL citations and previous patent citations among 275,486 patents with NPL citations. This shows that patents citing more previous patents generally also have more NPL citations in this dataset.

- I also want to find if other features or combinations of features have any interesting relationships with NPL citations. I plan to use machine learning to predict NPL citation counts and discover additional patterns which may provide new knowledge about recently granted patents.

### Data Sourcing:

#### Methodology for Retrieving Data:

- I decided to use the official USPTO Patent Grant Bibliographic XML dataset for the one-year period from October 21, 2025, to October 20, 2026, after discussing the dataset size and scope with Professor Acuña.

- I manually downloaded 53 weekly ZIP files and wrote Python code to extract the required information from the XML records.

- I stored the extracted data in CSV files for statistical analysis and visualizations.

- Due to the large size of the dataset, Professor Acuña approved storing both the original ZIP files and processed CSV files externally on drive and the links are provided in the project_exploration.md file.

The source I selected is:

- USPTO - Official US government's patent data (Patents): https://data.uspto.gov/bulkdata/datasets/ptblxml

#### Information Extracted from the Patent Records:

I extracted patent title (patent_name), patent number (patent_number), first-listed inventor country (patent_place), NPL citations (citations), inventor count (inventor_count), and previous patent citation count (patent_citation_count). I also calculated npl_citation_count and npl_citation_percentage, with the percentage calculated only when total citations were greater than zero. For exploratory analysis, I used 275,486 patents with NPL citations, while for machine learning, I decided to use all 381,723 patents, including those with zero NPL citations.

### Background Knowledge:

The following three references are related to the subject of patents, scientific publications, and innovation. They are about the project domain and not about technical machine learning or data science methods.

1. [B1] The History and Future of Scientific Publishing - Alan Kelly (2020), in *How Scientists Communicate*, Oxford University Press. https://doi.org/10.1093/oso/9780190936600.003.0002

2. [B2] Protecting your inventions: the patent system - Philip M. Webber (2003), *Nature Reviews Drug Discovery*, 2, 823-830. https://doi.org/10.1038/nrd1200

3. [B3] Patents and Innovation: Evidence from Economic History - Petra Moser (2013), *Journal of Economic Perspectives*, 27(1), 23-44. https://doi.org/10.1257/jep.27.1.23

### Related Work:


1. [R1] Knowledge flows from public science to industrial technologies - Lili Wang and Zexia Li (2021), *The Journal of Technology Transfer*, 46, 1232-1255. https://doi.org/10.1007/s10961-019-09738-9

2. [R2] Scientific novelty and technological impact - Reinhilde Veugelers and Jian Wang (2019), *Research Policy*, 48(6), 1362-1372. https://doi.org/10.1016/j.respol.2019.01.019

3. [R3] The increasing linkage between U.S. technology and public science - Francis Narin, Kimberly S. Hamilton, and Dominic Olivastro (1997), *Research Policy*, 26(3), 317-330. https://doi.org/10.1016/S0048-7333(97)00013-9

4. [R4] The dual frontier: Patented inventions and prior scientific advance - Mohammad Ahmadpoor and Benjamin F. Jones (2017), *Science*, 357(6351), 583-587. https://doi.org/10.1126/science.aam9527

5. [R5] Reliance on science: Worldwide front-page patent citations to scientific articles - Matt Marx and Aaron Fuegi (2020), *Strategic Management Journal*, 41(9), 1572-1594. https://doi.org/10.1002/smj.3145

6. [R6] Science quality and the value of inventions - Felix Poege, Dietmar Harhoff, Fabian Gaessler, and Stefano Baruffaldi (2019), *Science Advances*, 5(12), eaay7323. https://doi.org/10.1126/sciadv.aay7323

### Research Objectives:

I decided on the following four research objectives for this project:

- **RO1** -  I want to find patterns and relationships between the numerical and categorical features of patents. I have calculated minimum, maximum, median, Pearson correlations, six scatter plots for the four numerical features, and a country distribution graph. These help me understand the data before using it for prediction.

- **RO2** - I want to build a supervised machine learning model which can predict the number of NPL citations using the other information available in the patent. I will compare the model with a simple baseline and test it using records that are not included in training. I will be using a **regression model** will be a meaningful model since we need to predict the number of citations which is a real number- Integer.

- **RO3** -   I want to evaluate and defend the prediction model developed in RO2. For this, I will compare its prediction errors with a simple baseline, test it using patent records that were not included in training, and check whether the results are consistent across different groups of patents. I will also explain the limitations of the model.

- **RO4** -  I want to find which patent features have a higher relationship with the number of NPL citations and whether combinations of features show any additional patterns. I will explain what these results tell me about the patent records and what conclusions I can support using the data.


### Preregistration :

For the machine learning part, I decided to predict **npl_citation_count**, which is the number of NPL citations in a patent, including zero. 

The input features will be 
- patent_citation_count
-  patent_name
-  patent_place
- inventor_count. 

I will convert patent titles into research-related, mechanical or appearance-related, and other groups based on selected words. I selected patent_citation_count, patent_name, and patent_place as the three important features which I expect to have a significant impact on the prediction. I will not use patent_number, citations, or npl_citation_percentage as inputs because they are either identifiers or contain information about the target.

I have the following hypotheses for these three features and their combinations:

H1: I expect NPL citations to increase with previous patent citations because patents referencing more previous inventions may also reference more non-patent documents. My exploratory analysis showed a positive correlation of about 0.535 between these two counts.

H2: I expect patents with research-related words in their titles to have more NPL citations than patents with mechanical or appearance-related words, because research-related inventions may refer to more scientific information [R1, R5].

H3: I expect patents with US as the first-listed inventor country to have more NPL citations than the non-US group because patent types and citation practices may differ between countries [R1, R3].

H4: When previous patent citations increase, I expect NPL citations to increase more for research-related titles than mechanical or appearance-related titles, because research-related inventions may depend on more written technical information [R1, R5].

H5: I expect NPL citations to increase with previous patent citations in both US and non-US groups, but the increase may be larger for the US group because citation patterns may differ between countries [R1, R3].

H6: I expect research-related titles to have more NPL citations than mechanical or appearance-related titles in both country groups, but the difference may be larger in the US group because the type of invention and inventor country may together influence citation patterns [R1, R3, R5].

These are my expected relationships before testing the machine learning model. I will use all 381,723 patent records, including those with zero NPL citations, and compare the model predictions with a baseline using separate training and testing records.