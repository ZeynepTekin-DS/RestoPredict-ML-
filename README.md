🍔 GastroPredict-AI: Data-Driven Restaurant Location and Revenue Analysis System

APPLICATION LINK (Hugging Face):

 https://huggingface.co/spaces/zeynepptkn/RestoPredict-ML --https://github.com/ZeynepTekin-DS/RestoPredict-ML

PROJECT SUMMARY: 📖 This study was developed to minimize investment risks in the Quick Service Restaurant (QSR) sector and to determine the most profitable locations using mathematical models. By analyzing 37 different hidden demographic, commercial, and real estate-oriented parameters, the project offers a machine learning solution that predicts a restaurant's annual total revenue with high accuracy.
METHODS USED:

Champion Model (Random Forest Ensemble): 🧠 To capture the non-linear relationships within the data, an ensemble structure consisting of 4 different Random Forest models was established. Each model was trained on different subsets of the data to minimize variance and maximize the model's generalization ability.

Performance Excellence: ⚖️ Despite the limited data of 137 rows in the training set, the model achieved a competitive logarithmic error (RMSE) score of 0.2292, reaching an elite level on Kaggle leaderboards. Thanks to the 4-Fold Cross-Validation strategy, the model's stability was proven, maintaining a balance between training and validation errors.
DATA PREPROCESSING & FEATURE ENGINEERING:

Strategic Feature Engineering: 🖇️ The Days_Open (Number of Operational Days) feature was derived to measure the impact of time on revenue. Additionally, new year and month-based variables were generated from the date data to capture the economic conjuncture during the opening years, adding depth to the model.

Target Stabilization: 🛠️ To balance the high variance and outliers in the revenue data, a Log-Sqrt transformation was applied to the target variable. This method is a critical mathematical move that allows the model to predict restaurants with very high or very low turnovers more precisely.
KEY RESULTS:

High Precision Inference: 🏆 The model exhibits elite predictive performance with an RMSE score of 1,568,638.83 TL. This result corresponds to the Top 1% bracket in the Kaggle "Restaurant Revenue Prediction" competition standards, proving the model's high commercial foresight.

Critical Insights: 📊 Analysis proved that restaurants located in major cities (Istanbul, Ankara, Izmir) and businesses with a high operational age (Days_Open) produce much more stable and higher revenues. Furthermore, it was determined that specific demographic parameters (P-Factors) are more decisive in location selection than rental costs.
NOTES:

Interactive Interface: 🎨 Thanks to the centralized interface developed with Streamlit, users can enter only the opening date, city type, and restaurant format to receive a revenue forecast within seconds from the AI, which optimizes the 37 complex parameters in the background.

Production Deployment: ☁️ The model architecture and all data preprocessing pipelines were optimized in .joblib format and deployed live on Hugging Face Spaces. This study transforms subjective "location selection" decisions into a fully data-based "Investment Decision Support System."

Prepared By: Zeynep Tekin

Date: April 17, 2026