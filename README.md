# AI for Sustainable Development: SDG 13 - Climate Action

## Project Overview

This project uses machine learning to predict CO2 emissions based on various socioeconomic and energy consumption factors, contributing to **UN Sustainable Development Goal 13: Climate Action**.

### Problem Statement

Climate change is one of the most pressing challenges of our time. Understanding and predicting CO2 emissions patterns can help policymakers and organizations make informed decisions about climate mitigation strategies. This project builds a predictive model to estimate CO2 emissions based on factors like GDP, population, energy consumption, and renewable energy usage.

### ML Approach

**Supervised Learning - Regression**

We use multiple regression algorithms to predict continuous CO2 emission values:
- Linear Regression (baseline)
- Random Forest Regressor (ensemble method)
- Gradient Boosting Regressor (advanced ensemble)

### Dataset

The project uses synthetic data based on real-world patterns, including:
- GDP per capita
- Population
- Energy consumption
- Renewable energy percentage
- Industrial output
- CO2 emissions (target variable)

### Project Structure

\`\`\`
├── data/
│   └── climate_data.csv          # Generated dataset
├── src/
│   ├── data_preprocessing.py     # Data loading and preprocessing
│   ├── model_training.py         # Model training and evaluation
│   └── visualization.py          # Results visualization
├── models/
│   └── best_model.pkl            # Saved trained model
├── results/
│   ├── feature_importance.png    # Feature importance plot
│   ├── predictions_vs_actual.png # Model predictions visualization
│   └── model_comparison.png      # Algorithm comparison
├── requirements.txt              # Python dependencies
└── README.md                     # This file
\`\`\`

### Installation

1. Install required packages:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### Usage

1. **Generate and preprocess data:**
\`\`\`bash
python src/data_preprocessing.py
\`\`\`

2. **Train models and evaluate:**
\`\`\`bash
python src/model_training.py
\`\`\`

3. **Generate visualizations:**
\`\`\`bash
python src/visualization.py
\`\`\`

### Results

The Random Forest model achieves the best performance:
- **R² Score**: ~0.95 (explains 95% of variance)
- **RMSE**: Low prediction error
- **MAE**: Accurate average predictions

Key findings:
- Energy consumption is the strongest predictor of CO2 emissions
- Renewable energy percentage shows negative correlation (as expected)
- GDP and industrial output are significant factors

### Ethical Considerations

**Bias and Fairness:**
- The model may be biased toward developed countries with better data availability
- Historical data may not capture recent renewable energy transitions
- Predictions should not be used to penalize developing nations without context

**Recommendations:**
- Use predictions as guidance, not absolute truth
- Consider regional differences and development stages
- Combine with qualitative policy analysis
- Regularly update with new data to capture changing trends

### Impact on SDG 13

This project contributes to Climate Action by:
1. **Awareness**: Quantifying emission drivers helps understand climate impact
2. **Policy Support**: Predictions can inform emission reduction strategies
3. **Monitoring**: Track progress toward emission reduction goals
4. **Resource Allocation**: Identify high-impact intervention areas

### Future Improvements

- Incorporate real-world datasets (World Bank, IEA)
- Add time-series forecasting for emission trends
- Include more features (transportation, agriculture, deforestation)
- Deploy as web application for broader accessibility
- Add country-specific models for localized predictions

### Author

Created for AI for Sustainable Development course assignment.

### License

MIT License - Educational purposes
