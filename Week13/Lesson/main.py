import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Doc du lieu
df = pd.read_csv("breast_cancer_wisconsin.csv")

# Hien thi thong tin co ban
print("5 dong dau", df.head())
print("Dataset shape:", df.shape)
print("Info:", df.info())

print("Missing values:", df.isnull().sum().sum())

print(df["diagnosis"].value_counts())

# Truc quan hoa de nhin xem va hieu
sns.countplot(data=df, x="diagnosis")

plt.title("Distribution of Tumor Diagnosis")
plt.xlabel("Diagnosis")
plt.ylabel("Number of Samples")

# plt.show() # hien thi chart

# Input features
X = df.drop("diagnosis", axis=1)

# Target label
y = df["diagnosis"]

print("Features shape:", X.shape)
print("Target shape:", y.shape)

print("\nTarget values:")
print(y.unique())

# Thiet lap train va test

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nTraining label distribution:")
print(y_train.value_counts())

print("\nTesting label distribution:")
print(y_test.value_counts())

# Dicision Tree, Naive Bayes, kNN

from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
models = {
    "Decision Tree": DecisionTreeClassifier(
        max_depth=4,
        random_state=42
    ),

    "Naive Bayes": GaussianNB(),

    "kNN": KNeighborsClassifier(
        n_neighbors=7
    )
}

trained_models = {}
predictions = {}

for name, model in models.items():

    if name == "kNN":
        pipeline = Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", model)
        ])
    else:
        pipeline = Pipeline([
            ("classifier", model)
        ])

    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)

    trained_models[name] = pipeline
    predictions[name] = y_pred

    print(name, "completed!")

    from sklearn.metrics import accuracy_score

for name, y_pred in predictions.items():

    accuracy = accuracy_score(y_test, y_pred)

    print(f"{name}: {accuracy:.4f}")