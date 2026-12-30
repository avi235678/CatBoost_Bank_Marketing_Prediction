🏦 CATBOOST BANK MARKETING PREDICTION



📌 PROJECT OVERVIEW



The Bank Marketing Prediction project uses Machine Learning to predict whether a bank customer will subscribe to a term deposit.



This project uses the CatBoost Classifier algorithm to analyze customer information and predict subscription outcomes.



A Streamlit web application is developed to make predictions using customer details.



\---



🎯 PROJECT OBJECTIVES



\- Predict customer term deposit subscription.

\- Perform Exploratory Data Analysis (EDA).

\- Understand customer behavior and patterns.

\- Build a Machine Learning classification model.

\- Evaluate model performance using classification metrics.

\- Develop an interactive Streamlit web application.



\---



📂 DATASET INFORMATION



\- Total Records: 45,211

\- Total Features: 17

\- Input Features: 16

\- Target Variable: "y"

\- Target Classes: Yes / No

\- Duplicate Records: 0



Target Variable



\- "yes" – Customer subscribed to a term deposit.

\- "no" – Customer did not subscribe to a term deposit.



Target Distribution



\- No: 39,922

\- Yes: 5,289



The dataset contains an imbalanced target variable.



\---



🛠️ TECHNOLOGIES USED



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- CatBoost

\- Streamlit

\- Pickle

\- Jupyter Notebook

\- Git \& GitHub



\---



🔍 PROJECT WORKFLOW



1\. Data Collection

2\. Data Loading

3\. Data Understanding

4\. Data Cleaning

5\. Duplicate Value Checking

6\. Exploratory Data Analysis (EDA)

7\. Data Visualization

8\. Feature Selection

9\. Train-Test Split

10\. CatBoost Model Training

11\. Hyperparameter Tuning

12\. Model Evaluation

13\. Model Saving

14\. Streamlit Web Application Development



\---



📊 EXPLORATORY DATA ANALYSIS



Performed EDA to understand customer information and identify important patterns.



Visualizations



\- Target Distribution

\- Age Distribution

\- Job Distribution

\- Marital Status Analysis

\- Education Analysis

\- Account Balance Analysis

\- Housing Loan Analysis

\- Personal Loan Analysis

\- Contact Type Analysis

\- Campaign Analysis

\- Previous Campaign Outcome

\- Correlation Analysis



\---



🤖 MACHINE LEARNING MODEL



CatBoost Classifier



CatBoost is a gradient boosting algorithm that works effectively with categorical features.



Model Configuration



\- Algorithm: CatBoost Classifier

\- Iterations: 500

\- Learning Rate: 0.05

\- Depth: 6

\- Loss Function: Logloss

\- Evaluation Metric: AUC

\- Random State: 42



Categorical features were handled directly using CatBoost.



\---



⚙️ HYPERPARAMETER TUNING



Different parameter combinations were evaluated using a validation dataset.



Iterations| Learning Rate| Depth| Validation ROC-AUC

300| 0.05| 5| 0.93703

500| 0.05| 6| 0.94127

500| 0.03| 7| 0.93953



The second configuration achieved the highest validation ROC-AUC.



The original baseline model was selected as the final model based on its test-set performance.



\---



📈 FINAL MODEL EVALUATION



CatBoost Model Performance



Evaluation Metric| Score

Accuracy| 91.26%

Precision| 66.96%

Recall| 50.00%

F1-Score| 57.25%

ROC-AUC| 93.34%



Confusion Matrix



| Predicted No| Predicted Yes

Actual No| 7724| 261

Actual Yes| 529| 529



The model achieved a ROC-AUC score of 93.34% on the test set.



\---



🌐 STREAMLIT WEB APPLICATION



An interactive web application was developed using Streamlit.



Application Features



\- Customer Information Input Form

\- Age and Job Selection

\- Education and Marital Status Selection

\- Account Balance Information

\- Loan Information

\- Contact Information

\- Campaign Details

\- Customer Subscription Prediction

\- Subscription Probability Display



Application Screenshot



"Bank Marketing Prediction Output" (output.png)



\---



📁 PROJECT STRUCTURE



CatBoost\_Bank\_Marketing\_Prediction/

│

├── dataset/

│

├── graphs/

│

├── models/

│   └── Final\_CatBoost\_Model.pkl

│

├── notebooks/

│

├── reports/

│

├── app.py

│

├── output.png

│

├── requirements.txt

│

├── .gitignore

│

└── README.md



\---



🚀 HOW TO RUN THE PROJECT



Step 1: Clone Repository



git clone YOUR\_GITHUB\_REPOSITORY\_URL



Step 2: Navigate to Project Folder



cd CatBoost\_Bank\_Marketing\_Prediction



Step 3: Install Dependencies



pip install -r requirements.txt



Step 4: Run Streamlit Application



streamlit run app.py



The application will open in your browser.



\---



💡 KEY INSIGHTS



\- The dataset contains more customers who did not subscribe than customers who subscribed.

\- Customer job, contact type, month and campaign-related information provide useful predictive signals.

\- CatBoost handles categorical features without requiring manual one-hot encoding.

\- ROC-AUC is useful for evaluating the model's ability to distinguish between the two classes.

\- Call duration is an important model feature, but it is only known after a customer call.



Note: This model uses call duration, so its predictions are based on information available after the call rather than a purely pre-call prediction.



\---



🏁 CONCLUSION



This project demonstrates the complete Machine Learning workflow, from data preprocessing and exploratory analysis to model training, evaluation and deployment.



The CatBoost Classifier achieved 91.26% accuracy and 93.34% ROC-AUC on the test set.



The Streamlit application provides an interactive interface for predicting customer term deposit subscriptions.





\# Streamlit Web Application



\## Application Screenshots



!\[Bank Marketing Prediction Output](output.png)



\---



👩‍💻 AUTHOR



Shubhangi Salunke



Aspiring Data Scientist | Python | Machine Learning | Deep Learning | SQL



⭐ If you find this project useful, don't forget to star the repository!

