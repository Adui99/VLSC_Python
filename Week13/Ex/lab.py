# Nhiệm vụ A: Đọc và khám phá dữ liệu
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("bank_marketing_practice.csv") # Đọc dữ liệu từ file CSV
print(df.head())                                # Xem 5 dòng đầu
print("Shape:", df.shape)                       # Kiểm tra số dòng, số cột
print("Info:", df.info())                     # Xem kiểu dữ liệu từng cột
print("Missing:\n",df.isnull().sum())          # Đếm giá trị thiếu
print("Target counts:", df["y"].value_counts()) # Đếm số lượng nhãn yes/no

sns.countplot(data=df, x="y")                   # Vẽ biểu đồ phân bố nhãn
plt.title("Distribution of target classes")
plt.tight_layout()
plt.savefig("target_distribution.png", dpi=150) # Lưu ảnh để nộp báo cáo
plt.show()


# Nhiệm vụ B: Tách X, y và chia tập dữ liệu
from sklearn.model_selection import train_test_split

X = df.drop(columns=["y"]) # Tách đặc trưng đầu vào (bỏ cột nhãn y)
y = df["y"]                # Lấy cột nhãn cần dự đoán

# Chia 80% train / 20% test, stratify=y giữ nguyên tỷ lệ yes/no
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("Train/Test shapes:", X_train.shape, X_test.shape)
print("Train ratio:\n", y_train.value_counts(normalize=True))
print("Test ratio:\n", y_test.value_counts(normalize=True))


# Nhiệm vụ C: Tiền xử lý và huấn luyện mô hình
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.base import clone
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

# Phân loại danh sách cột số và cột chữ
num_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
cat_cols = X.select_dtypes(include=["object", "string", "str"]).columns.tolist()

# Pipeline xử lý cột số: điền thiếu bằng median rồi chuẩn hóa
numeric_prep = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
# Pipeline xử lý cột chữ: điền thiếu bằng mode rồi mã hóa One-Hot
categorical_prep = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore")),
])
# Gộp tiền xử lý vào ColumnTransformer để tránh rò rỉ dữ liệu
preprocess = ColumnTransformer([
    ("num", numeric_prep, num_cols),
    ("cat", categorical_prep, cat_cols),
])

# Tạo 3 pipeline cho 3 mô hình (dùng clone để mỗi mô hình có bộ xử lý riêng)
models = {
    "Decision Tree (depth=5)": Pipeline([
        ("prep", clone(preprocess)),
        ("model", DecisionTreeClassifier(max_depth=5, random_state=42)),
    ]),
    "KNN (k=7)": Pipeline([
        ("prep", clone(preprocess)),
        ("model", KNeighborsClassifier(n_neighbors=7)),
    ]),
    "GaussianNB": Pipeline([
        ("prep", clone(preprocess)),
        # GaussianNB yêu cầu ma trận đặc (dense array)
        ("dense", FunctionTransformer(
            lambda x: x.toarray() if hasattr(x, "toarray") else x,
            accept_sparse=True
        )),
        ("model", GaussianNB()),
    ]),
}

preds = {}
for name, pipe in models.items():
    pipe.fit(X_train, y_train)         # Huấn luyện trên tập train
    preds[name] = pipe.predict(X_test) # Dự đoán trên tập test
    print(name, "trained")


# Nhiệm vụ D: Đánh giá mô hình
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)

rows = []
for name, y_pred in preds.items():
    # Tính ma trận nhầm lẫn với thứ tự nhãn [yes, no]
    cm = confusion_matrix(y_test, y_pred, labels=["yes", "no"])
    tp, fn, fp, tn = cm[0, 0], cm[0, 1], cm[1, 0], cm[1, 1]
    print(f"\n{name}")
    print("CM [yes, no]:\n", cm, f"(TP={tp}, FN={fn}, FP={fp}, TN={tn})")
    print(classification_report(y_test, y_pred, zero_division=0))
    # Lưu các chỉ số đánh giá của lớp yes vào danh sách
    rows.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision_yes": precision_score(y_test, y_pred, pos_label="yes", zero_division=0),
        "Recall_yes": recall_score(y_test, y_pred, pos_label="yes", zero_division=0),
        "F1_yes": f1_score(y_test, y_pred, pos_label="yes", zero_division=0),
    })


# Nhiệm vụ E: So sánh và cải thiện (CV & siêu tham số)
from sklearn.model_selection import cross_val_score

print("\nBảng so sánh và 5-fold CV (F1-macro)")
for row in rows:
    name = row["Model"]
    # Đánh giá chéo 5-fold trên tập train theo F1-macro
    scores = cross_val_score(models[name], X_train, y_train, cv=5, scoring="f1_macro")
    row["CV_F1_macro_mean"] = scores.mean()
    row["CV_F1_macro_std"] = scores.std()

comparison_df = pd.DataFrame(rows)
print(comparison_df.to_string(index=False))
comparison_df.to_csv("model_comparison.csv", index=False) # Xuất bảng so sánh

print("\nThử Decision Tree max_depth")
for d in [3, 5, 8]:
    pipe = Pipeline([
        ("prep", clone(preprocess)),
        ("model", DecisionTreeClassifier(max_depth=d, random_state=42)),
    ])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    print(
        f"d={d} | Acc={accuracy_score(y_test, pred):.4f} "
        f"| Rec_yes={recall_score(y_test, pred, pos_label='yes', zero_division=0):.4f} "
        f"| F1_yes={f1_score(y_test, pred, pos_label='yes', zero_division=0):.4f}"
    )

print("\nThử KNN k")
for k in [3, 5, 7, 9]:
    pipe = Pipeline([
        ("prep", clone(preprocess)),
        ("model", KNeighborsClassifier(n_neighbors=k)),
    ])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    print(
        f"k={k} | Acc={accuracy_score(y_test, pred):.4f} "
        f"| Rec_yes={recall_score(y_test, pred, pos_label='yes', zero_division=0):.4f} "
        f"| F1_yes={f1_score(y_test, pred, pos_label='yes', zero_division=0):.4f}"
    )


# Trả lời câu hỏi báo cáo
# 1. Dataset có 2.000 dòng, 13 đặc trưng (4 cột số, 9 cột phân loại) và cột nhãn là y.
# 2. Lớp no chiếm đa số (1.682 dòng, 84.1%) so với yes (318 dòng, 15.9%).
#    Điều này làm Accuracy dễ bị ảo: mô hình đoán toàn no vẫn đạt ~84.1% nhưng không tìm được khách hàng tiềm năng.
# 3. Dùng OneHotEncoder cho job, marital, education để chuyển chữ sang vector nhị phân,
#    tránh gán thứ tự số giả làm sai lệch ý nghĩa dữ liệu phân loại.
# 4. Cần chuẩn hóa (StandardScaler) cho KNN vì KNN tính khoảng cách giữa các điểm;
#    nếu không chuẩn hóa, cột có biên độ lớn như balance sẽ lấn át age, campaign, previous.
# 5. GaussianNB có Recall lớp yes cao nhất (0.4531, bắt đúng 29/64 khách yes).
#    Ý nghĩa: phù hợp khi ngân hàng muốn hạn chế bỏ sót khách hàng tiềm năng.
# 6. Nếu ngân sách gọi điện hạn chế, nên ưu tiên Precision (hoặc cân bằng F1)
#    để giảm gọi nhầm khách không đăng ký (ví dụ Decision Tree depth=3 có Precision 0.5882, chỉ FP=7;
#    còn GaussianNB có FP=88 dù Recall cao).

# Kết luận
# - Bộ dữ liệu mất cân bằng lớp rõ rệt nên không thể chỉ dựa vào Accuracy.
# - Chọn GaussianNB nếu ưu tiên bắt tối đa khách tiềm năng (Recall yes cao).
# - Chọn Decision Tree (max_depth=3) nếu ưu tiên tiết kiệm chi phí gọi điện (Precision cao, ít FP).
