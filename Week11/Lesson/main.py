# import lib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# doc du lieu
df = pd.read_csv("customer_data_preprocessing_lab.csv")
# print(df.head())
# print(df.info())
# print(df.shape)
# print(df.describe())

# Kiem tra missing value
print(df.isnull().sum())
missing_percent = df.isnull().mean()*100
print(missing_percent)
print("==========================================================")

# Kiem tra du lieu bi trung lap
print("Duplicate rows:", df.duplicated().sum())
print(df[df.duplicated()])
print("==========================================================")

# Xu ly du lieu bi trung lap
df = df.drop_duplicates()
print(df.duplicated().sum())
print(df.shape)
print("==========================================================")

# Xu ly du lieu khong hop le / ngoai lai
print(df[
    (df["age"] < 18) |
    (df["age"] > 100)
])
print(df[
    (df["annual_income_million_vnd"] < 0)
])
print(df[
    (df["spending_score"] < 0) |
    (df["spending_score"] > 100)
])
print(df[
    (df["visits_per_month"] < 0)
])
print("==========================================================")

# Loc
df.loc[
    (df["age"] < 18) |
    (df["age"] > 100),
    "age"
] = np.nan

df.loc[
    (df["annual_income_million_vnd"] < 0),
    "annual_income_million_vnd"
] = np.nan

df.loc[
    (df["spending_score"] < 0) |
    (df["spending_score"] > 100),
    "spending_score"
] = np.nan

df.loc[
    (df["visits_per_month"] < 0),
    "visits_per_month"
] = np.nan
print("==========================================================")

# Truc quan hoa bang bieu do
# plt.figure(figsize=(10,4))
# sns.boxplot(x=df["annual_income_million_vnd"])
# plt.title("Annual Income - Boxplot")
# plt.xlabel("Annual Income (Million VND)")
# plt.show()

# Chuan hoa du lieu chu
df["gender"] = (
    df["gender"]
    .replace({
        "Male": "Male",
        "male": "Male",
        "M": "Male",
        "Nam": "Male",
        "F": "Female",
        "female": "Female",
        "Nu": "Female"
    })
)
df["city"] = df["city"].replace({
    "Ho Chi Minh": "Ho Chi Minh City",
    "HCMC": "Ho Chi Minh City"
})
df["membership"] = df["membership"].str.title()
print(df["gender"].value_counts(dropna=False))
print(df["city"].value_counts(dropna=False))
print(df["membership"].value_counts(dropna=False))
print("==========================================================")

# Xu ly du lieu bi thieu
numeric_cols = [
    "age",
    "annual_income_million_vnd",
    "spending_score",
    "visits_per_month"
]
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

categorical_cols = [
    "gender",
    "city",
    "membership"
]
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print(df.isnull().sum())

# Ma hoa du lieu => du lieu so nhi phan 0 1 (dummies)
df_encoded = pd.get_dummies(
    df,
    columns=[
        "gender",
        "city",
        "membership"
    ],
    dtype=int
)
print(df_encoded.head())
print(df_encoded.shape)
print("==========================================================")

# %%

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

numeric_cols = [
    "age",
    "annual_income_million_vnd",
    "spending_score",
    "visits_per_month"
]

df_encoded[numeric_cols] = scaler.fit_transform(
    df_encoded[numeric_cols]
)

print(df_encoded.head())

# %%
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Load original data
df_pipe = pd.read_csv("customer_data_preprocessing_lab.csv")

# Define invalid values as missing
df_pipe.loc[(df_pipe["age"] < 18) | (df_pipe["age"] > 100), "age"] = np.nan
df_pipe.loc[df_pipe["annual_income_million_vnd"] < 0, "annual_income_million_vnd"] = np.nan
df_pipe.loc[(df_pipe["spending_score"] < 0) | (df_pipe["spending_score"] > 100), "spending_score"] = np.nan
df_pipe.loc[df_pipe["visits_per_month"] < 0, "visits_per_month"] = np.nan

# Normalize categorical values
df_pipe["gender"] = df_pipe["gender"].replace({
    "Male": "Male",
    "male": "Male",
    "M": "Male",
    "Nam": "Male",
    "F": "Female",
    "female": "Female",
    "Nu": "Female"
})

df_pipe["city"] = df_pipe["city"].replace({
    "Ho Chi Minh": "Ho Chi Minh City",
    "HCMC": "Ho Chi Minh City"
})

df_pipe["membership"] = df_pipe["membership"].str.title()

# Remove exact duplicates
df_pipe = df_pipe.drop_duplicates()

# Define features
numeric_cols = [
    "age",
    "annual_income_million_vnd",
    "spending_score",
    "visits_per_month"
]

categorical_cols = [
    "gender",
    "city",
    "membership"
]

X = df_pipe[numeric_cols + categorical_cols]

# Split train and test
X_train, X_test = train_test_split(
    X,
    test_size=0.2,
    random_state=42
)

# Numerical pipeline
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical pipeline
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine pipelines
preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_cols),
    ("cat", categorical_pipeline, categorical_cols)
])

# Fit on training data
X_train_processed = preprocessor.fit_transform(X_train)

# Transform testing data
X_test_processed = preprocessor.transform(X_test)

print("Train shape:", X_train_processed.shape)
print("Test shape:", X_test_processed.shape)

print("Missing values handled successfully!")

# Luu du lieu ra file
df_encoded.to_csv(
    "customer_data_cleaned.csv", index=False
)
print("Ghi file thanh cong")
