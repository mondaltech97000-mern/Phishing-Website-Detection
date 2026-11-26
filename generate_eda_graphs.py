
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(
    "data/raw/PhiUSIIL_Phishing_URL_Dataset.csv"
)

# Create output folder
output_dir = "reports/eda"
os.makedirs(output_dir, exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Website Class Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="label")
plt.title("Distribution of Website Classes")
plt.xlabel("Website Label")
plt.ylabel("Number of Websites")
plt.xticks([0, 1], ["Phishing", "Legitimate"])
plt.tight_layout()
plt.savefig(f"{output_dir}/01_class_distribution.png", dpi=300)
plt.close()

# 2. Correlation with Target
correlation = (
    df.corr(numeric_only=True)["label"]
    .drop("label")
    .sort_values()
)

plt.figure(figsize=(10, 12))
correlation.plot(kind="barh")
plt.title("Feature Correlation with Target Label")
plt.xlabel("Correlation Coefficient")
plt.tight_layout()
plt.savefig(f"{output_dir}/02_feature_target_correlation.png", dpi=300)
plt.close()

# 3. Correlation Heatmap
top_features = (
    correlation.abs()
    .sort_values(ascending=False)
    .head(12).index.tolist()
)

top_features.append("label")
corr_matrix = df[top_features].corr()

plt.figure(figsize=(12, 9))
sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)
plt.title("Correlation Heatmap of Important Features")
plt.tight_layout()
plt.savefig(f"{output_dir}/03_correlation_heatmap.png", dpi=300)
plt.close()

# 4. Numerical Feature Distributions
features = [
    "URLLength", "DomainLength",
    "URLSimilarityIndex", "LineOfCode",
    "LargestLineLength", "NoOfExternalRef",
    "NoOfImage", "NoOfJS"
]

plt.figure(figsize=(15, 10))

for i, column in enumerate(features, 1):
    plt.subplot(4, 2, i)
    sns.histplot(df[column], bins=50, kde=True)
    plt.title(f"Distribution of {column}")

plt.tight_layout()
plt.savefig(f"{output_dir}/04_feature_distributions.png", dpi=300)
plt.close()

# 5. URL and Domain Length
plt.figure(figsize=(12, 5))

for i, column in enumerate(["URLLength", "DomainLength"], 1):
    plt.subplot(1, 2, i)
    sns.boxplot(data=df, x="label", y=column)
    plt.title(f"{column} by Website Class")
    plt.xlabel("0 = Phishing, 1 = Legitimate")

plt.tight_layout()
plt.savefig(f"{output_dir}/05_url_domain_length.png", dpi=300)
plt.close()

# 6. Feature Comparison
features_to_plot = [
    "URLLength", "URLSimilarityIndex",
    "LineOfCode", "NoOfExternalRef",
    "DomainTitleMatchScore", "NoOfImage"
]

plot_data = df.groupby("label")[features_to_plot].mean().T

plot_data.columns = ["Phishing (0)", "Legitimate (1)"]

plot_data.plot(kind="bar", figsize=(14, 7))
plt.title("Feature Comparison: Phishing vs Legitimate")
plt.xlabel("Features")
plt.ylabel("Average Values")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(f"{output_dir}/06_feature_comparison.png", dpi=300)
plt.close()

print("EDA graphs saved successfully!")

for file in os.listdir(output_dir):
    print(file)
