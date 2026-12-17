# Nap thu vien va doc du lieu
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")
# print(df.shape)

# Hien thi du cac cot khi in bang
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Xem thong tin nhanh du lieu
print("Du lieu 5 dong dau:", df.head())
df.info()

# Thong ke mo ta
print("==== Thong ke cot so ====")
print(df.describe().round(2))

print("==== Thong ke cot phan loai ====")
print(df.describe(exclude="number"))

# So sanh mean median cua gia ve
print("==== Gia ve ====")
print("Mean:", round(df["fare"].mean(), 2))
print("Median:", round(df["fare"].median(), 2))
print("Max:", round(df["fare"].max(), 2))

# Kiem tra du lieu
print("==== Gia tri thieu ====")
missing = df.isna().sum()
missing_pct = (missing / len(df) * 100).round(1)
bang_thieu = pd.DataFrame({"so_thieu": missing, "ti_le_%": missing_pct})
bang_thieu = bang_thieu[bang_thieu["so_thieu"] > 0]
print(bang_thieu.sort_values("so_thieu", ascending=False))

# Ti le song sot
print("==== Ti le song sot ====")
print("Tong the:", round(df["survived"].mean(), 3))
print("==== Theo gioi tinh ====")
print(df.groupby("sex")["survived"].mean().round(3))
print("==== Theo hang ve ====")
print(df.groupby("pclass")["survived"].mean().round(3))

# Bang cheo gioi tinh va hang ve
print("==== Bang cheo: ti le song sot theo gioi tinh va hang ve ====")
bang_cheo = pd.crosstab(df["sex"], df["pclass"], values=df["survived"], aggfunc="mean").round(2)
print(bang_cheo)

# Truc quan hoa - ve 3 bieu do
# Phan bo tuoi theo song sot
plt.figure(figsize=(8, 4))
sns.histplot(data=df, x="age", hue="alive", bins=20)
plt.title("Pha bo hanh khach song sot")
plt.xlabel("Tuoi")
plt.ylabel("So hanh khach")
plt.show()

# Gia ve theo hang ve
plt.figure(figsize=(8, 4))
sns.boxplot(data=df, x="pclass", y="fare")
plt.title("Gia ve theo hang ve")
plt.xlabel("Hang ve")
plt.ylabel("Gia ve")
plt.show()

# So nguoi song/chet theo gioi tinh
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="sex", hue="alive")
plt.title("So hanh khach song sot theo gioi tinh")
plt.xlabel("Gioi tinh")
plt.ylabel("So hanh khach")
plt.show()

corr = df.select_dtypes("number").corr().round(2)
print("==== Ma tran tuong quan ====")
print(corr)

plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=1, vmax=1)
plt.title("Tuong quan giua cac cot so")
plt.show()

# Tim ngoai lai cua gia ve bang quy tac 1.5 IQR
q1 = df["fare"].quantile(0.25)
q3 = df["fare"].quantile(0.75)
iqr = q3 - q1
nguong_tren = q3 + 1.5 * iqr

print("==== Ngoai lai cua gia ve ====")
print("Q1:", round(q1, 2))
print("Q3:", round(q3, 2))
print("IQR:", round(iqr, 2))
print("Nguong tren:", round(nguong_tren, 2))

ngoai_lai = df[df["fare"] > nguong_tren]
print("So ve ngoai lai:", len(ngoai_lai))
print("Ngoai lai thuoc hang ve nao")
print(ngoai_lai[pclass].value_counts())
print("Ti le song cua nhom ngoai lai:", round(ngoai_lai["survived"].mean(), 3))
