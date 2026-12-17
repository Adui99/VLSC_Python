from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Duong dan file du lieu (tu dong tim dung thu muc chua file .py)
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "customer_data_preprocessing_lab.csv"
OUTPUT_CLEAN_PATH = BASE_DIR / "customer_data_cleaned.csv"

# A. Kham pha du lieu
df = pd.read_csv(DATA_PATH)
print("=== 5 DONG DAU ===")
print(df.head())
print("\n=== KICH THUOC ===")
print(df.shape)
print("\n=== THONG TIN COT & KIEU DU LIEU ===")
print(df.info())
print("\n=== THONG KE MO TA ===")
print(df.describe(include="all"))

print("\n=== SO LUONG & TY LE MISSING VALUES ===")
missing_summary = pd.DataFrame({
    "missing_count": df.isnull().sum(),
    "missing_percent": (df.isnull().mean() * 100).round(2),
})
print(missing_summary)

# B. Kiem tra trung lap va gia tri bat hop ly
print("\n=== KIEM TRA TRUNG LAP ===")
dup_count = df.duplicated().sum()
print("Duplicate rows:", dup_count)
if dup_count > 0:
    print(df[df.duplicated(keep=False)])

print("\n=== KIEM TRA GIA TRI BAT HOP LY / NGOAI LAI ===")
invalid_age_mask = (df["age"] < 18) | (df["age"] > 100)
invalid_income_mask = df["annual_income_million_vnd"] < 0
invalid_score_mask = (df["spending_score"] < 0) | (df["spending_score"] > 100)
invalid_visits_mask = df["visits_per_month"] < 0

print("Invalid age (<18 or >100):", int(invalid_age_mask.sum()))
print(df.loc[invalid_age_mask, ["customer_id", "age"]])

print("Invalid annual_income_million_vnd (<0):", int(invalid_income_mask.sum()))
print(df.loc[invalid_income_mask, ["customer_id", "annual_income_million_vnd"]])

print("Invalid spending_score (<0 or >100):", int(invalid_score_mask.sum()))
print(df.loc[invalid_score_mask, ["customer_id", "spending_score"]])

print("Invalid visits_per_month (<0):", int(invalid_visits_mask.sum()))
print(df.loc[invalid_visits_mask, ["customer_id", "visits_per_month"]])

# C. Lam sach du lieu
df_clean = df.drop_duplicates().copy()

gender_map = {
    "Male": "Male",
    "male": "Male",
    "M": "Male",
    "Nam": "Male",
    "Female": "Female",
    "female": "Female",
    "F": "Female",
    "Nu": "Female",
    "Nữ": "Female",
}
city_map = {
    "Ho Chi Minh": "Ho Chi Minh City",
    "HCMC": "Ho Chi Minh City",
    "TP.HCM": "Ho Chi Minh City",
    "TPHCM": "Ho Chi Minh City",
}

def normalize_category(series: pd.Series, mapping: dict | None = None, to_title: bool = False) -> pd.Series:
    s = series.astype("string").str.strip()
    if mapping is not None:
        s = s.replace(mapping)
    if to_title:
        s = s.str.title()
    # Tra ve object voi np.nan de tuong thich on dinh voi SimpleImputer / OneHotEncoder
    return s.astype(object).where(s.notna(), np.nan)

df_clean["gender"] = normalize_category(df_clean["gender"], mapping=gender_map, to_title=False)
df_clean["city"] = normalize_category(df_clean["city"], mapping=city_map, to_title=False)
df_clean["membership"] = normalize_category(df_clean["membership"], mapping=None, to_title=True)

# Danh dau gia tri khong hop le thanh NaN
df_clean.loc[(df_clean["age"] < 18) | (df_clean["age"] > 100), "age"] = np.nan
df_clean.loc[df_clean["annual_income_million_vnd"] < 0, "annual_income_million_vnd"] = np.nan
df_clean.loc[(df_clean["spending_score"] < 0) | (df_clean["spending_score"] > 100), "spending_score"] = np.nan
df_clean.loc[df_clean["visits_per_month"] < 0, "visits_per_month"] = np.nan

# Loai bo lai dong trung neu phat sinh sau chuan hoa / gan NaN
df_clean = df_clean.drop_duplicates().copy()

numeric_cols = [
    "age",
    "annual_income_million_vnd",
    "spending_score",
    "visits_per_month",
]
categorical_cols = [
    "gender",
    "city",
    "membership",
]

# Ban sao da dien gia tri thieu de luu file sach va demo encoding/scaling truc tiep
df_filled = df_clean.copy()
for col in numeric_cols:
    df_filled[col] = df_filled[col].fillna(df_filled[col].median())
for col in categorical_cols:
    df_filled[col] = df_filled[col].fillna(df_filled[col].mode()[0])

print("\n=== KIEM TRA SAU LAM SACH ===")
print("Missing after cleaning:\n", df_filled.isnull().sum())
print("Duplicate rows after cleaning:", df_filled.duplicated().sum())
print("Clean shape:", df_filled.shape)

df_filled.to_csv(OUTPUT_CLEAN_PATH, index=False)
print("Da ghi file:", OUTPUT_CLEAN_PATH)

# D. Encoding va Scaling
df_encoded = pd.get_dummies(
    df_filled[numeric_cols + categorical_cols],
    columns=categorical_cols,
    dtype=int,
)
scaler = StandardScaler()
df_encoded[numeric_cols] = scaler.fit_transform(df_encoded[numeric_cols])

print("\n=== DU LIEU SAU ENCODING & SCALING ===")
print(df_encoded.head())
print("Encoded shape:", df_encoded.shape)

# E. Pipeline chuan & tranh Data Leakage (khong dung customer_id)
X = df_clean[numeric_cols + categorical_cols]

X_train, X_test = train_test_split(
    X,
    test_size=0.2,
    random_state=42,
)

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_cols),
    ("cat", categorical_pipeline, categorical_cols),
])

# Fit tren X_train, chi transform tren X_test
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

feature_names = preprocessor.get_feature_names_out()
df_train_final = pd.DataFrame(X_train_processed, columns=feature_names, index=X_train.index)
df_test_final = pd.DataFrame(X_test_processed, columns=feature_names, index=X_test.index)

print("\n=== KET QUA PIPELINE ===")
print("X_train_processed shape:", X_train_processed.shape)
print("X_test_processed shape:", X_test_processed.shape)
print("Features:", list(feature_names))
print(df_train_final.head())
