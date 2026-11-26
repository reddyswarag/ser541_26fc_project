#### SERX94: Statistical Evaluation
#### Project Title: Beyond Publications: From Research to Patents
#### Swarag Reddy Battu
#### 11/25/2026

## Evaluation Metrics

### Metric 1

**MAE (Mean Absolute Error):**

**Choice Justification:** I choose this metric because MAE calculates the average prediction error between two numerical values ignoring the sign, which tells us how much difference is present between the predicted and actual output. For our project, our predictions are numerical values and this helps us estimate how close our prediction is to the actual output which is npl_citation_count.

**Interpretation:** We can interpret this as if MAE is small then our predictions are close to the actual output on average, and if it is large then our predictions differ more from the actual output.

### Metric 2

**RMSE (Root Mean Squared Error):**

**Choice Justification:** This metric is chosen because our dataset is very large and some patents contain very large numbers of NPL citations. RMSE gives more importance to larger prediction errors because it squares the differences before calculating the average and taking the square root. This helps us understand whether our model is making some very large prediction errors.

**Interpretation:** We can interpret this as if RMSE is large then our model is making larger prediction errors, and if it is low then the model generally has smaller squared errors compared to a model with a larger RMSE.

## Alternative Models

### Base Model

**Construction:** This model was constructed using the normal equation taught in class by computing the coefficients directly from the input dataset. For this model, I used only patent_citation_count as the input feature to predict the number of NPL citations.

**Evaluation:** This model had MAE = 9.41838352545999 and RMSE = 39.9527839701923.

### Alternative 1 - Main Model

**Construction:** This model was constructed using the stochastic gradient descent regression function SGDRegressor provided by the sklearn library, with an initial learning rate eta0 = 0.01 and maximum iterations = 100.

**Evaluation:** This model had MAE = 6662202326.486663 and RMSE = 16601424031.735.

The prediction errors were extremely large compared to the baseline model and other alternative models. This might be because the gradient descent algorithm became unstable due to the learning rate and the unscaled input features. Therefore, this model did not perform well on the testing dataset.

### Alternative 2 - Linear Regression

**Construction:** This model was constructed using the LinearRegression function in the sklearn library for which the coefficients are calculated using numerical methods and no alpha or iteration limit was provided.

**Evaluation:** This model had MAE = 12.431074577529012 and RMSE = 41.35095609188605.

Both MAE and RMSE were higher than the baseline model, which means this model performed worse than the baseline on the testing dataset.

### Alternative 3 - Lasso Regression

**Construction:** This model was constructed using the Lasso regression function provided by the sklearn library with alpha = 0.01 and maximum iterations = 1000. Lasso uses L1 regularization, which reduces some coefficients to zero and helps select important features from the large number of patent-title words.

**Evaluation:** This model had MAE = 9.293594508497067 and RMSE = 38.86429616738418.

Both MAE and RMSE were lower than the baseline model and the other models I tested. This means Lasso performed better in predicting NPL citation counts on the testing dataset.

### Alternative 4 - Ridge Regression

**Construction:** This model was constructed using the Ridge regression function provided by the sklearn library with alpha = 0.01. Ridge uses L2 regularization, which reduces the magnitude of the model coefficients.

**Evaluation:** This model had MAE = 11.847389922524009 and RMSE = 38.917723021255476.

The MAE was higher than the baseline model, but the RMSE was lower. This means Ridge performed better than the baseline according to RMSE but worse according to MAE.

## Best Model

**Lasso Regression Model:** I have selected Lasso Regression as my best model because among the other models which I used, like Ridge, Linear Regression and Linear Regression using stochastic gradient descent which was my initial main model, Lasso had the lowest MAE and RMSE.The Lasso model had MAE = 9.293594508497067 and RMSE = 38.86429616738418, which were also lower than the baseline model results.I did not expect Lasso to perform better than the other models until I tested them. So the Lasso model with alpha = 0.01 was the best performing model among the models I used.