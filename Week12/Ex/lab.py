import matplotlib.pyplot as plt
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import pandas as pd

# Nhiệm vụ 1: Đọc dữ liệu
transactions = []

with open("retail_transactions.csv", encoding="utf-8") as file:
  for line in file:
    line = line.strip()
    if line:
      items = [item.strip() for item in line.split(",") if item.strip()]
      transactions.append(items)

print("Tổng số giao dịch:", len(transactions))
print("5 giao dịch đầu tiên:")
for transaction in transactions[:5]:
  print(transaction)

# Nhiệm vụ 2: Mã hóa dữ liệu
te = TransactionEncoder()
array = te.fit(transactions).transform(transactions)

df = pd.DataFrame(array, columns=te.columns_)

print(df.head())
print("Kích thước DataFrame:", df.shape)

# Nhiệm vụ 3: Phân tích Support và vẽ biểu đồ Top 10 sản phẩm
support = df.mean().sort_values(ascending=False)
print(support.head(10))

top_10 = support.head(10)

# Biểu đồ 1: Top 10 sản phẩm phổ biến nhất
plt.figure(figsize=(10, 5))
top_10.plot(kind="bar")
plt.title("Top 10 sản phẩm phổ biến nhất")
plt.xlabel("Tên sản phẩm")
plt.ylabel("Support")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Nhiệm vụ 4: Chạy Apriori với min_support = 0.05
frequent_itemsets = apriori(df, min_support=0.05, use_colnames=True)
frequent_itemsets = frequent_itemsets.sort_values(by="support", ascending=False)

print("Tổng số frequent itemsets:", len(frequent_itemsets))
print(frequent_itemsets.head(10))

# Nhiệm vụ 5: Thử nghiệm các ngưỡng Min Support và vẽ biểu đồ ảnh hưởng
min_supports = [0.10, 0.05, 0.03, 0.02, 0.01]
results = []

for s in min_supports:
  itemsets = apriori(df, min_support=s, use_colnames=True)
  print(f"Support {s}: {len(itemsets)}")
  results.append({"Min Support": s, "Total Itemsets": len(itemsets)})

result_df = pd.DataFrame(results)
print(result_df)

# Biểu đồ 2: Ảnh hưởng của Min Support lên số lượng Frequent Itemsets
plt.figure(figsize=(10, 5))
plt.plot(result_df["Min Support"], result_df["Total Itemsets"], marker="o")
plt.title("Effect of Min Support on Frequent Itemsets")
plt.xlabel("Minimum Support")
plt.ylabel("Number of Frequent Itemsets")
plt.gca().invert_xaxis()
plt.grid(True)
plt.tight_layout()
plt.show()

# Nhiệm vụ 6: Sinh luật kết hợp
rules = association_rules(
    frequent_itemsets, metric="confidence", min_threshold=0.30
)

rules_view = rules[
    ["antecedents", "consequents", "support", "confidence", "lift"]
]

print(rules_view.head(10))

# Nhiệm vụ 7: Lọc luật có lift > 1, sắp xếp giảm dần, lấy Top 10 và xuất CSV
rules_lift = rules_view[rules_view["lift"] > 1].sort_values(
    by=["lift", "confidence"], ascending=False
)

print("Top 5 luật có Lift > 1:")
print(rules_lift.head(5))

top_10_rules = rules_lift.head(10).copy()
top_10_rules["antecedents"] = top_10_rules["antecedents"].apply(
    lambda x: ", ".join(sorted(list(x)))
)
top_10_rules["consequents"] = top_10_rules["consequents"].apply(
    lambda x: ", ".join(sorted(list(x)))
)

top_10_rules.to_csv("top_10_rules.csv", index=False, encoding="utf-8-sig")
print("Đã xuất file top_10_rules.csv")

# Câu hỏi phân tích
# 1. Sản phẩm có Support cao nhất là milk (0.3660, 366/1000 giao dịch), tiếp
#    theo là bread (0.3090) và cooking_oil (0.2740). Đây là các nhu yếu phẩm
#    tiêu dùng hằng ngày nên tần suất xuất hiện cao.
# 2. Khi giảm Min Support (0.10 -> 0.05 -> 0.03 -> 0.02 -> 0.01), số lượng
#    Frequent Itemsets tăng mạnh (37 -> 63 -> 128 -> 211 -> 400) vì ngưỡng lọc
#    nới lỏng hơn, giữ thêm các tập mục ít phổ biến hơn.
# 3. Không. Confidence chỉ phản ánh P(B|A); nếu B vốn có Support cao,
#    Confidence có thể cao nhưng Lift không nhất thiết vượt trội (thậm chí <= 1).
# 4. Ví dụ luật toothpaste -> shampoo (support=0.101, confidence=1.000,
#    lift=6.8966): hai sản phẩm này xuất hiện cùng nhau cao gấp ~6.9 lần mức
#    kỳ vọng độc lập, phù hợp để trưng bày cạnh nhau hoặc làm combo bán kèm.
# 5. Association Rules chỉ đo sự đồng xuất hiện (tương quan) trong hóa đơn,
#    không chứng minh được việc mua A gây ra mua B do thiếu kiểm soát yếu tố
#    gây nhiễu, thói quen tiêu dùng hoặc khuyến mãi.
