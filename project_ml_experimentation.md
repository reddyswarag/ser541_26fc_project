
#### SERX94: Experimentation
#### Beyond Publications: From Research to Patents
#### Swarag Reddy Battu
#### 11/24/2026

## Explainable Records

I have selected the top two records after shuffling the dataset which can be reproduced because of the seed. 

### Record 1

**Raw Data:**

- Patent Name: Image forming system including varnish applying unit
- Patent Place: JP
- Patent Citation Count: 16
- Inventor Count: 7
- Actual NPL Citation Count: 1
- Predicted NPL Citation Count: 2.9760346221181777

**Prediction Explanation:**

This prediction is meaningful according to the domain because this patent which says image forming system including varnish applying unit might be some image creation patent which might require some npl citations which they need to use in order to implement or create their patent idea which is meaning ful for this prediction and the prediction is also pretty close to the actual NPL citation count.

### Record 2

**Raw Data:**

- Patent Name: Semi-finished powdery food product based on vegetable food and a process for production thereof
- Patent Place: IT
- Patent Citation Count: 5
- Inventor Count: 1
- Actual NPL Citation Count: 4
- Predicted NPL Citation Count: 2.5803574739827675

**Prediction Explanation:**

This record has a food product related patent which might require some NPL citations like the research papers related to food department which might help them acieve their idea and get the patent and the prediction says 2.58 something which is reasonable because this is a regression output and its natural to produce a decimal output so this output is reasonable for this domain.

## Interesting Features

During preregistration, I selected patent_citation_count, patent_name and patent_place as the three features which I expected to affect NPL citations. I used these for experimentation and kept inventor_count unchanged.

## Feature A

**Feature:** patent_citation_count

**Justification:**

This feature represents the number of earlier patents cited by a patent. During exploratory analysis, I found a Pearson correlation of approximately 0.535 between patent citations and NPL citations among patents containing NPL references.I selected this feature because patents referring to more previous inventions may also refer to more non patent documents. I wanted to check how changing this count affects the model's prediction.

## Feature B

**Feature:** patent_name

**Justification:**

I selected this feature because it provides information about the invention. My dataset contains patents related to electronic systems, communication methods, mechanical systems and different products.

During training, I used CountVectorizer with binary encoding to convert patent title words into numerical features. I selected research related, mechanical and appearance related words to compare how different patent titles affect the model's prediction.

## Feature C

**Feature:** patent_place

**Justification:**

This feature represents the country of the first listed inventor. All the patents were granted by the USPTO, so this field represents the inventor's country and not the country where the patent was granted.

I selected this feature because I wanted to find whether patents associated with inventors from different countries show different citation patterns. Different countries may have different types of inventions, research activities and citation practices. I wanted to check whether changing the inventor country affects the predicted number of NPL citations.

## Experiments

For experimentation, I selected the Lasso Regression model with alpha = 0.01, which performed best among the models in my previous evaluation.I first selected two records from the testing dataset to compare their actual NPL citation counts with the model's predictions.

The first patent was "Image forming system including varnish applying unit", with JP as the inventor country, 16 previous patent citations and 7 inventors. Its actual NPL citation count was 1, while the model predicted approximately 2.9760.

The second patent was "Semi-finished powdery food product based on vegetable food and a process for production thereof", with IT as the inventor country, 5 previous patent citations and 1 inventor. Its actual NPL citation count was 4, while the model predicted approximately 2.5804.

For the six experiments, I selected three important features: patent citation count (A), patent title (B) and inventor country (C).I used the first testing patent as the base record for varying feature A. For the other experiments, I created three groups of patent-title words:

- Research: semiconductor, transistor, silicon, wafer, artificial, intelligence, neural, learning, language, model and llm.
- Mechanical: mechanical, gear, shaft and bearing.
- Appearance: ornamental, decorative and texture.

I manually selected words representing three types of patents: research-related, mechanical, and appearance-related inventions and verified each selected word against the vocabulary generated by CountVectorizer and the actual dataset to confirm that the words were present in our dataset. I used these words to compare how different patent titles affect the predicted NPL citation counts while keeping the other features constant.


I used CountVectorizer to convert these words into binary features. The research title contained 11 active word features, the mechanical title contained 4 and the appearance title contained 3.I selected patent citation counts of 0, 5, 10, 20, 50 and 100. For experiments involving patent titles and countries, I used 20 patent citations, US as the fixed country and 7 inventors.For comparing inventor countries, I used US and the average predictions of all other countries available in the country mapping.I first changed each feature separately and then tested their combinations A-B, A-C and B-C. I used the same trained Lasso model and feature encoding throughout the experiments.

### Varying A

**Prediction Trend Seen:**

I used the first testing patent, "Image forming system including varnish applying unit", with JP as the inventor country and 7 inventors. I changed only the patent citation count.

The predictions were:

- 0 patent citations: -0.1070
- 5 patent citations: 0.8564
- 10 patent citations: 1.8199
- 20 patent citations: 3.7468
- 50 patent citations: 9.5276
- 100 patent citations: 19.1621

I observed that increasing the number of previous patent citations increased the predicted NPL citation count.

For example, increasing patent citations from 10 to 20 increased the prediction from approximately 1.82 to 3.75. Increasing the count to 100 resulted in approximately 19.16 predicted NPL citations.

This follows the same positive direction as the relationship I found during exploratory analysis.

However, the model predicted -0.1070 NPL citations when the patent citation count was zero. This is a limitation because a patent cannot have a negative number of NPL citations.

### Varying B

**Prediction Trend Seen:**

I compared three groups of patent-title words while keeping patent citations at 20, inventor country as US and inventor count at 7.

The predictions were:

- Research: 18.8148
- Mechanical: 7.0358
- Appearance: 7.0358

I found that the research-related title produced the highest prediction, approximately 18.81 NPL citations.

The mechanical and appearance-related titles produced identical predictions of approximately 7.04 NPL citations.

The difference between the research title and the other two titles was approximately 11.78 NPL citations.

During model analysis, I found that words such as neural, learning, model and semiconductor had nonzero coefficients in the selected Lasso model. These words contributed to the difference in prediction.

However, the selected mechanical and appearance words had zero coefficients, which explains why both categories produced the same prediction.

I found that changing the title affected the prediction when the selected words had nonzero coefficients. These results apply to the specific words used in the experiment and cannot represent all research, mechanical or appearance-related patents.

### Varying C

**Prediction Trend Seen:**

I compared the US inventor country with the average prediction of all non-US countries available in the country mapping.

I kept the research-related title, 20 patent citations and 7 inventors unchanged.

The predictions were:

- US: 18.8148
- Non-US Average: 18.1725

I found that US produced a slightly higher prediction than the non-US average.

The difference was approximately 0.6423 NPL citations.

This supports the expected direction of my hypothesis for these selected inputs. However, the country values were converted into numerical identifiers during training, so the results should not be interpreted as evidence that patents from the US necessarily contain more NPL citations.

### Varying A and B Together

**Prediction Trend Seen:**

For this experiment, I tested the six patent citation counts with each of the three patent-title groups. The inventor country remained US and the inventor count remained 7.

For the research-related title, increasing patent citations from 0 to 100 increased the prediction from 14.9610 to 34.2302.

For the mechanical title, the prediction increased from 3.1820 to 22.4511.

For the appearance title, the prediction also increased from 3.1820 to 22.4511.

At 20 patent citations, the research title produced 18.8148 predicted NPL citations, while the mechanical and appearance titles produced 7.0358.

I observed that predictions increased with patent citations for all three categories. However, the difference between the research title and the other two titles remained approximately 11.78 at every citation count.

This means the research title produced higher predictions, but the rate of increase caused by patent citations was the same for all three categories.

I did not observe an additional interaction between patent citation count and patent title beyond their individual effects.

### Varying A and C Together

**Prediction Trend Seen:**

For this experiment, I changed the patent citation count and inventor country together. I used the research-related title and kept the inventor count at 7.

I compared US predictions with the average predictions of the non-US countries.

At 0 patent citations:

- US: 14.9610
- Non-US Average: 14.3186

At 20 patent citations:

- US: 18.8148
- Non-US Average: 18.1725

At 100 patent citations:

- US: 34.2302
- Non-US Average: 33.5878

I found that increasing patent citations increased the predicted NPL citation count for both groups.

US produced slightly higher predictions than the non-US average at every selected citation count.

However, the difference between US and the non-US average remained approximately 0.6423 even when patent citations increased from 0 to 100.

This shows that both features affected the prediction, but the increase caused by patent citations remained the same for both country groups.

I did not observe an additional interaction between patent citation count and inventor country.

### Varying B and C Together

**Prediction Trend Seen:**

For the last experiment, I compared the three patent-title categories between US and the average of non-US countries. I kept the patent citation count at 20 and inventor count at 7.

For the research-related title:

- US: 18.8148
- Non-US Average: 18.1725

For the mechanical title:

- US: 7.0358
- Non-US Average: 6.3935

For the appearance-related title:

- US: 7.0358
- Non-US Average: 6.3935

I found that the research-related title produced higher predictions than the mechanical and appearance-related titles in both country groups.

US produced approximately 0.6423 more predicted NPL citations than the non-US average for each title category.

The difference between the research title and the other two categories remained approximately 11.78 for both US and the non-US average.

This means changing the inventor country affected the prediction, but it did not change the difference between the selected title categories.

I did not observe any additional interaction between patent title and inventor country beyond their individual effects.

### Conclusion

From the six experiments, I found a consistent positive relationship between the number of previous patent citations and predicted NPL citation counts.

I also found that the selected research-related title produced higher predictions than the mechanical and appearance-related titles. This happened because some research-related words had nonzero coefficients in the Lasso model.

The US inventor country produced slightly higher predictions than the average of non-US countries in the selected experiments.

However, the experiments involving combinations of features did not show any additional interaction beyond their individual effects. This is consistent with the structure of the selected linear regression model because the model does not contain explicit interaction terms.

I also found that the model sometimes predicted negative NPL citation counts, which are not possible in actual patent records. Another limitation is that inventor countries were represented using numerical identifiers, which do not have a natural numerical order.

These experiments helped me understand how the trained model uses different patent features to predict NPL citations. The results describe the model's behavior for the selected inputs and do not establish that changing these features would directly change the actual number of NPL citations in a patent.