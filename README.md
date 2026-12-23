
# Dynamic Pricing Engine

An ML-based application for product demand prediction and experimental pricing analysis using Python, Random Forest Regression, and Streamlit.

## Project Overview

The Dynamic Pricing Engine predicts product demand based on product characteristics, customer segment, region, unit price, and discount.

It also evaluates different candidate prices and identifies the price with the highest model-estimated revenue.

## Objectives

- Predict product demand using machine learning.
- Analyze the relationship between product prices and predicted demand.
- Estimate potential revenue at different price points.
- Display pricing analysis through an interactive dashboard.

## Dataset

Sample Superstore Dataset

- Records: 9,977 (after duplicate removal)
- Features include Category, Sub-Category, Region, Segment, Sales, Quantity, and Discount.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Random Forest Regression
- Streamlit
- Joblib

## Machine Learning Workflow

1. Data collection
2. Data cleaning and preprocessing
3. Exploratory Data Analysis
4. Feature engineering
5. One-hot encoding
6. Train-test split (80:20)
7. Random Forest Regression
8. Model evaluation
9. Pricing analysis and visualization

## Model Evaluation

| Metric | Result |
|---|---:|
| MAE | 1.746 |
| MSE | 5.000 |
| RMSE | 2.236 |
| R² Score | 0.003 |

The model currently has limited predictive performance. Its pricing outputs should be treated as experimental estimates.

## Application Features

- Interactive product input fields
- Product demand prediction
- Estimated sales calculation
- Comparison of 21 candidate prices
- Model-estimated revenue visualization
- Experimental revenue-maximizing price suggestion

## Deployment

Built and deployed using Streamlit Community Cloud.

## Limitations

- The model has low predictive accuracy.
- The dataset is historical and does not contain real-time market conditions.
- The pricing recommendation is based on model-estimated revenue, not validated market demand.
- Additional data and model improvements are required for practical pricing decisions.

## Future Improvements

- Improve model accuracy.
- Incorporate competitor pricing and market demand.
- Explore advanced regression algorithms.
- Introduce real-time pricing data.
- Add profit and cost-based optimization.

## Author

Kanishkha J

