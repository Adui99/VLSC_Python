# import matplotlib
# import matplotlib.pyplot as plt
# import numpy as np
# import pandas as pd

# print(matplotlib.__version__)

# # VD 1
# # Tao figure & axes
# fig, ax = plt.subplots()

# # Ve bieu do duong plot(x, y). x => truc hoanh / y => truc tung
# '''
# x = [1, 2, 3]
# y = [2, 4, 6]
# Cac diem du lieu
# x       y       toa do
# 1       2       (1, 2)
# 2       4       (2, 4)
# 3       6       (3, 6)
# '''
# ax.plot([1, 2 ,3], [2, 4, 6])

# # Dat tieu de cho chart
# ax.set_title("My first chart")

# plt.show()


# # VD 2
# tests = [1,2,3,4,5]
# scores = [5,6,7,6.5,9]

# fig, ax = plt.subplots()
# ax.plot(tests, scores, marker='o', color='blue')
# ax.set_title("Student Learning Progress")
# ax.set_xlabel("Test Number")
# ax.set_ylabel("Score")
# ax.grid(True)

# plt.show()


# # VD 3
# x = np.linspace(0, 10, 100) # tao 100 phan tu tu 0 -> 10
# fig, ax = plt.subplots(figsize=(8,4)) # inch
# ax.plot(x, np.sin(x), label='sin(x)')
# ax.plot(
#     x,
#     np.cos(x),
#     label="cos(x)",
#     linestyle="--"
# )
# ax.set_title("Ham sin va cos")
# ax.set_xlabel("x")
# ax.set_ylabel("y")

# ax.legend()
# ax.grid(alpha=0.3) 

# plt.savefig("hinh.png", dpi=150)
# plt.show()


# VD 4

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. KHOI TAO DU LIEU
np.random.seed(7)
months = [1, 2, 3, 4, 5, 6]
branches = ["Q1", "Q7", "Thu Duc", "Binh Thanh"]
products = ["Laptop", "Man hinh", "Ban phim", "Chuot", "Tai nghe"]

# 2. TAO 1000 DON HANG NGAU NHIEN
n = 1000
records = []
for i in range(n):
    month = int(np.random.choice(months))
    branch = str(np.random.choice(branches))
    product = str(np.random.choice(products))
    quantity = int(np.random.randint(1, 6))
    unit_price = int(
        np.random.choice([200000, 300000, 500000, 800000, 1000000])
    )
    revenue = quantity * unit_price
    records.append({
        "ma_don": i + 1,
        "thang": month,
        "chi_nhanh": branch,
        "san_pham": product,
        "so_luong": quantity,
        "don_gia": unit_price,
        "doanh_thu": revenue,
    })

# Chuyen danh sach thanh DataFrame
df = pd.DataFrame(records)

# 3. XEM TONG QUAN DU LIEU
print("\n========== 10 DON HANG DAU TIEN ==========")
print(df.head(10))

print("\n========== THONG TIN DU LIEU ==========")
df.info()

print("\n========== THONG KE DU LIEU ==========")
print(df.describe())

print("\nTong so don hang:", len(df))

# 4. PHAN TICH DOANH THU THEO THANG
revenue_by_month = df.groupby("thang")["doanh_thu"].sum().reindex(months, fill_value=0)
print("\n========== DOANH THU THEO THANG ==========")
print(revenue_by_month)

# 5. PHAN TICH DOANH THU THEO CHI NHANH
revenue_by_branch = df.groupby("chi_nhanh")["doanh_thu"].sum().reindex(branches, fill_value=0)
print("\n========== DOANH THU THEO CHI NHANH ==========")
print(revenue_by_branch)

# 6. PHAN TICH SO LUONG SAN PHAM DA BAN
quantity_by_product = df.groupby("san_pham")["so_luong"].sum().reindex(products, fill_value=0)
print("\n========== SO LUONG SAN PHAM DA BAN ==========")
print(quantity_by_product)

# 7. TAO BANG TONG HOP DOANH THU
pivot = df.pivot_table(
    index="thang",
    columns="chi_nhanh",
    values="doanh_thu",
    aggfunc="sum",
    fill_value=0,
).reindex(index=months, columns=branches, fill_value=0)

print("\n========== BANG TONG HOP DOANH THU ==========")
print(pivot)

# 8. BIEU DO DOANH THU THEO THANG
plt.figure(figsize=(8, 4))
plt.plot(
    revenue_by_month.index,
    revenue_by_month.values / 1_000_000,
    marker="o",
    linewidth=2,
)
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Million VND)")
plt.xticks(months)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# 9. BIEU DO DOANH THU THEO CHI NHANH
plt.figure(figsize=(8, 4))
plt.bar(
    revenue_by_branch.index,
    revenue_by_branch.values / 1_000_000,
)
plt.title("Revenue by Branch")
plt.xlabel("Branch")
plt.ylabel("Revenue (Million VND)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

# 10. BIEU DO SO LUONG SAN PHAM DA BAN
plt.figure(figsize=(8, 4))
plt.bar(
    quantity_by_product.index,
    quantity_by_product.values,
)
plt.title("Quantity Sold by Product")
plt.xlabel("Product")
plt.ylabel("Quantity")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

# 11. BIEU DO DOANH THU THEO THANG VA CHI NHANH
pivot_million = pivot / 1_000_000
pivot_million.plot(kind="bar", figsize=(10, 5))
plt.title("Monthly Revenue by Branch")
plt.xlabel("Month")
plt.ylabel("Revenue (Million VND)")
plt.xticks(rotation=0)
plt.legend(title="Branch")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

# 12. XAY DUNG DASHBOARD TONG HOP
fig, axes = plt.subplots(2, 2, figsize=(14, 8))

# Bieu do 1: Doanh thu theo thang
axes[0, 0].plot(
    revenue_by_month.index,
    revenue_by_month.values / 1_000_000,
    marker="o",
    linewidth=2,
)
axes[0, 0].set_title("Revenue by Month")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Million VND")
axes[0, 0].set_xticks(months)
axes[0, 0].grid(alpha=0.3)

# Bieu do 2: Doanh thu theo chi nhanh
axes[0, 1].bar(
    revenue_by_branch.index,
    revenue_by_branch.values / 1_000_000,
)
axes[0, 1].set_title("Revenue by Branch")
axes[0, 1].set_ylabel("Million VND")
axes[0, 1].grid(axis="y", alpha=0.3)

# Bieu do 3: So luong san pham
axes[1, 0].bar(
    quantity_by_product.index,
    quantity_by_product.values,
)
axes[1, 0].set_title("Quantity by Product")
axes[1, 0].set_ylabel("Quantity")
axes[1, 0].grid(axis="y", alpha=0.3)

# Bieu do 4: Doanh thu theo thang va chi nhanh
pivot_million.plot(kind="bar", ax=axes[1, 1])
axes[1, 1].set_title("Monthly Revenue by Branch")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Million VND")
axes[1, 1].tick_params(axis="x", rotation=0)
axes[1, 1].legend(title="Branch", fontsize=8)
axes[1, 1].grid(axis="y", alpha=0.3)

# Hien thi Dashboard
plt.suptitle("SALES ANALYSIS DASHBOARD", fontsize=16)
plt.tight_layout()
plt.show()

# 13. KET THUC
print("\n========== ANALYSIS COMPLETED ==========")
