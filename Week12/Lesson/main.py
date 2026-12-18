import matplotlib.pyplot as plt
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

# Bước 1: Đọc dữ liệu
transactions = []
with open("groceries.csv", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line:
            items = [item.strip() for item in line.split(",") if item.strip()]
            transactions.append(items)

print("Tổng số giao dịch:", len(transactions))
print("5 giao dịch đầu tiên:")
for transaction in transactions[:5]:
    print(transaction)

# Bước 2 & 3: Mã hóa và chuyển thành DataFrame
te = TransactionEncoder()
array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(array, columns=te.columns_)
print(df.head())

# Bước 4: Tính Support và vẽ Top 10
support = df.mean().sort_values(ascending=False)
print(support.head(10))

top_10 = support.head(10)
plt.figure(figsize=(10, 5))
top_10.plot(kind="bar")
plt.title("Top 10 sản phẩm phổ biến nhất")
plt.xlabel("Tên sản phẩm")
plt.ylabel("Support")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Bước 5: Apriori & thực nghiệm Min Support
supports = [0.05, 0.03, 0.01]
experiments = {}
results = []

for s in supports:
    itemsets = apriori(df, min_support=s, use_colnames=True)
    experiments[s] = itemsets
    results.append({"Min Support": s, "Total Itemsets": len(itemsets)})
    print(f"Support {s}: {len(itemsets)}")

result_df = pd.DataFrame(results)
frequent_itemsets = experiments[0.05].sort_values(by="support", ascending=False)
print(frequent_itemsets.head(10))

# Bước 6: Luật kết hợp (Association Rules)
if not frequent_itemsets.empty:
    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=0.3,
    )
    if not rules.empty:
        rules_view = rules[
            ["antecedents", "consequents", "support", "confidence", "lift"]
        ].sort_values(by="confidence", ascending=False)
        print(rules_view.head(10))
    else:
        print("Không có luật nào đạt min_threshold=0.3 với min_support=0.05.")
else:
    print("Không có frequent itemsets nào với min_support=0.05.")

# Bước 7: Vẽ biểu đồ ảnh hưởng của Min Support
plt.figure(figsize=(10, 5))
plt.plot(
    result_df["Min Support"],
    result_df["Total Itemsets"],
    marker="o",
)
plt.title("Effect of Min Support on Frequent Itemsets")
plt.xlabel("Minimum Support")
plt.ylabel("Number of Frequent Itemsets")
plt.gca().invert_xaxis()
plt.grid(True)
plt.tight_layout()
plt.show()
