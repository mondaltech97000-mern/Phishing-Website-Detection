# Phishing Website Detection Using Machine Learning

A Machine Learning project that analyzes website-related features to identify phishing and legitimate websites. The project focuses on data exploration, preprocessing, model evaluation, and incorrect prediction analysis.

## Project Overview

Phishing websites are designed to deceive users into sharing sensitive information, such as passwords, banking details, and personal data.

The objective of this project is to build and evaluate Machine Learning models that can classify websites as phishing or legitimate using extracted website and URL-related features.

## Project Objectives

- Analyze and understand the phishing website dataset.
- Perform Exploratory Data Analysis (EDA).
- Identify important features and relationships.
- Preprocess the dataset for Machine Learning.
- Train and evaluate classification models.
- Compare model performance using evaluation metrics.
- Analyze incorrect predictions, including False Positives and False Negatives.
- Visualize prediction confidence for incorrect classifications.

## Dataset Information

**Dataset:** `PhiUSIIL_Phishing_URL_Dataset.csv`

| Property | Details |
|---|---|
| Dataset records | 235,795 |
| Number of columns | 56 |
| Target column | `label` |
| Problem type | Binary Classification |
| Data type | Structured tabular data |

The dataset contains website and URL-related features that help distinguish phishing websites from legitimate websites.

**Target variable:** `label`

- `0` – Phishing
- `1` – Legitimate

## Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning and evaluation |
| Jupyter Notebook | Data analysis and experimentation |

## Project Workflow

1. Dataset collection and loading
2. Data understanding and inspection
3. Exploratory Data Analysis (EDA)
4. Feature correlation analysis
5. Data preprocessing
6. Model training
7. Model prediction
8. Model performance evaluation
9. Confusion matrix analysis
10. ROC curve comparison
11. Incorrect prediction analysis
12. Prediction confidence visualization

## Exploratory Data Analysis (EDA)

EDA was performed to understand the dataset, examine feature distributions, compare website classes, and identify relationships between features.

### 1. Website Class Distribution

![Website Class Distribution](reports/eda/01_class_distribution.png)

Shows the distribution of phishing and legitimate website records.

### 2. Feature Correlation with Target

![Feature Target Correlation](reports/eda/02_feature_target_correlation.png)

Displays the correlation between numerical features and the target variable.

### 3. Correlation Heatmap

![Correlation Heatmap](reports/eda/03_correlation_heatmap.png)

Visualizes relationships among selected important features and the target variable.

### 4. Numerical Feature Distributions

![Feature Distributions](reports/eda/04_feature_distributions.png)

Shows the distributions of selected numerical features.

### 5. URL and Domain Length Analysis

![URL and Domain Length](reports/eda/05_url_domain_length.png)

Compares URL length and domain length between phishing and legitimate websites.

### 6. Feature Comparison

![Feature Comparison](reports/eda/06_feature_comparison.png)

Compares average feature values across phishing and legitimate website classes.

## Model Evaluation and Performance

Multiple classification models were evaluated and compared using standard Machine Learning performance metrics.

### 1. Accuracy Comparison

![Accuracy Comparison](reports/accuracy_comparison.png)

Compares the accuracy scores of the evaluated models.

### 2. Precision Comparison

![Precision Comparison](reports/precision_comparison.png)

Compares precision scores across the evaluated models.

### 3. Recall Comparison

![Recall Comparison](reports/recall_comparison.png)

Compares recall scores across the evaluated models.

### 4. F1-Score Comparison

![F1 Score Comparison](reports/f1_score_comparison.png)

Compares the F1-scores of the evaluated models.

### 5. Precision and Recall Comparison

![Precision Recall Comparison](reports/precision_recall_comparison.png)

Provides a combined comparison of precision and recall.

### 6. Final Model Performance

![Final Model Performance](reports/final_model_performance.png)

Provides an overview of the final model's evaluation results.

## Confusion Matrix and ROC Curve

### Confusion Matrix

![Confusion Matrix](reports/final_confusion_matrix.png)

The confusion matrix helps identify correct and incorrect classifications:

- True Positive (TP)
- True Negative (TN)
- False Positive (FP)
- False Negative (FN)

### ROC Curve Comparison

![ROC Curve](reports/roc_curve_comparison.png)

The ROC curve compares the classification performance of evaluated models at different decision thresholds.

## Incorrect Prediction and Confidence Analysis

Incorrect predictions were analyzed to understand where the model makes classification mistakes.

Two important error types were examined:

- **False Positive (FP):** A legitimate website incorrectly classified as phishing.
- **False Negative (FN):** A phishing website incorrectly classified as legitimate.

### Average Confidence of Incorrect Predictions

![Incorrect Prediction Confidence](reports/error_confidence.png)

The average prediction confidence for incorrect predictions was:

| Error Type | Average Confidence |
|---|---:|
| False Negative | 72.13% |
| False Positive | 58.24% |

**Observation:**

The model showed a higher average prediction confidence for False Negative errors (72.13%) than False Positive errors (58.24%).

False Negative errors are particularly important in phishing detection because a phishing website may be incorrectly identified as legitimate.

## Project Reports

The `reports/` directory contains generated visualizations and evaluation results.

Important output files include:

- `final_model_metrics.csv`
- `model_evaluation_results.csv`
- `final_classification_report.json`
- `incorrect_predictions.csv`

## Project Folder Structure

```text
Phishing-Website-Detection/
│
├── data/
│   └── raw/
│       └── PhiUSIIL_Phishing_URL_Dataset.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── 02_data_preprocessing.ipynb
│
├── reports/
│   ├── eda/
│   │   ├── 01_class_distribution.png
│   │   ├── 02_feature_target_correlation.png
│   │   ├── 03_correlation_heatmap.png
│   │   ├── 04_feature_distributions.png
│   │   ├── 05_url_domain_length.png
│   │   └── 06_feature_comparison.png
│   │
│   ├── accuracy_comparison.png
│   ├── precision_comparison.png
│   ├── recall_comparison.png
│   ├── f1_score_comparison.png
│   ├── precision_recall_comparison.png
│   ├── final_model_performance.png
│   ├── final_confusion_matrix.png
│   ├── roc_curve_comparison.png
│   ├── error_confidence.png
│   ├── final_model_metrics.csv
│   ├── model_evaluation_results.csv
│   ├── final_classification_report.json
│   └── incorrect_predictions.csv
│
├── generate_eda_graphs.py
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: This structure highlights the main project files and reports. Update it if your actual folder structure changes.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Phishing-Website-Detection
```

### 3. Create a Virtual Environment

```bash
py -3.11 -m venv venv
```

### 4. Activate the Virtual Environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

### 6. Run Jupyter Notebook

```bash
jupyter notebook
```

Open the notebooks inside the `notebooks/` directory to explore the analysis and project workflow.

## Future Improvements

- Improve model performance through hyperparameter tuning.
- Explore additional feature selection techniques.
- Reduce False Negative predictions.
- Test models on new and unseen website data.
- Develop a web application for real-time phishing website detection.
- Improve prediction explainability.

## Author

**Akash Mondal**

Machine Learning | Data Science | Python

---

**Project:** Phishing Website Detection Using Machine Learning