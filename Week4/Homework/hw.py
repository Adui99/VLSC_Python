import pandas as pd
import numpy as np

# Đọc file dữ liệu
df = pd.read_csv('stationery_orders.csv', encoding = "utf-8")

# --- CÂU 1: Khám phá dữ liệu ---
print("--- CÂU 1 ---")
print("5 dòng đầu:\n", df.head())
print("5 dòng cuối:\n", df.tail())
print("Số dòng, số cột:", df.shape)
print("Tên cột và kiểu dữ liệu:\n", df.dtypes)
print("Thống kê giá trị thiếu:\n", df.isnull().sum())
print("Số dòng trùng lặp hoàn toàn:", df.duplicated().sum())
print("Số OrderID bị lặp:", df['OrderID'].duplicated().sum())

for col in ['Product', 'Category', 'City', 'PaymentMethod']:
    print(f"Giá trị khác nhau của {col}:", df[col].unique())

# Nhận xét: Số lượng giá trị duy nhất lớn hơn thực tế là do lỗi dữ liệu bẩn (chứa khoảng trắng thừa như 'ha noi ', viết hoa viết thường hỗn độn như 'HCM', 'Hcm', 'Ho Chi Minh City')

# --- CÂU 2: Làm sạch dữ liệu ---
print("\n--- CÂU 2 ---")
print("Số dòng trước khi làm sạch:", len(df))
clean_df = df.copy()

# Đề xuất:
# Dòng trùng lặp: Xóa bỏ để tránh tính trùng.Giá trị thiếu / Không hợp lệ (<= 0$): Điền giá trị trung vị (median) của nhóm sản phẩm hoặc xóa bỏ tùy tỷ lệ thiếu để không làm sai lệch mô hình.

# Chuẩn hóa khoảng trắng và chữ hoa/thường
for col in ['Product', 'Category', 'City', 'PaymentMethod']:
    if clean_df[col].dtype == object:
        clean_df[col] = clean_df[col].str.strip().str.title()

# Đồng bộ tên thành phố
city_map = {'Hcm': 'Ho Chi Minh', 'Tp.Hcm': 'Ho Chi Minh', 'Ho Chi Minh City': 'Ho Chi Minh', 'Hanoi': 'Ha Noi', 'Danang': 'Da Nang'}
clean_df['City'] = clean_df['City'].replace(city_map)

# Tìm các dòng thiếu dữ liệu hoặc không hợp lệ
print("Dòng thiếu Quantity/UnitPrice:\n", clean_df[clean_df['Quantity'].isnull() | clean_df['UnitPrice'].isnull()])
print("Dòng thiếu City/Discount:\n", clean_df[clean_df['City'].isnull() | clean_df['Discount'].isnull()])
print("Dòng có Quantity <= 0 hoặc UnitPrice <= 0:\n", clean_df[(clean_df['Quantity'] <= 0) | (clean_df['UnitPrice'] <= 0)])

# Chuyển đổi OrderDate sang kiểu ngày tháng
clean_df['OrderDate'] = pd.to_datetime(clean_df['OrderDate'])
print("Số dòng sau khi làm sạch:", len(clean_df))

# --- CÂU 3: Phân tích ngoại lai ---
print("\n--- CÂU 3 ---")
Q1 = clean_df['Quantity'].quantile(0.25)
Q3 = clean_df['Quantity'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
print(f"Q1: {Q1}, Q3: {Q3}, IQR: {IQR}")

outliers = clean_df[(clean_df['Quantity'] < lower_bound) | (clean_df['Quantity'] > upper_bound)]
print("Các dòng ngoại lai (OrderID, Product, Quantity):\n", outliers[['OrderID', 'Product', 'Quantity']])

# So sánh khi giữ và khi loại ngoại lai
no_outliers_df = clean_df[~((clean_df['Quantity'] < lower_bound) | (clean_df['Quantity'] > upper_bound))]
print("Thống kê Quantity - Giữ ngoại lai (mean, median, max, sum):\n", clean_df['Quantity'].agg(['mean', 'median', 'max', 'sum']))
print("Thống kê Quantity - Loại ngoại lai (mean, median, max, sum):\n", no_outliers_df['Quantity'].agg(['mean', 'median', 'max', 'sum']))

# --- CÂU 4: Mã hóa dữ liệu ---
print("\n--- CÂU 4 ---")
cat_encoded = pd.get_dummies(clean_df['Category'], dtype=int)
pay_encoded = pd.get_dummies(clean_df['PaymentMethod'], dtype=int)
print("5 dòng sau mã hóa Category:\n", cat_encoded.tail())
print("5 dòng sau mã hóa PaymentMethod:\n", pay_encoded.tail())
# Giải thích:
# Trong mỗi nhóm cột mã hóa, mỗi dòng chỉ có một số 1 và các cột còn lại là số 0 (vì một sản phẩm/phương thức thanh toán tại một thời điểm chỉ thuộc về đúng một danh mục).
# Vì sao không nên gán số nguyên (Stationery = 1, Books = 2,...): Vì các thuật toán học máy sẽ hiểu nhầm đây là thứ tự lớn nhỏ (ví dụ Art Supplies = 4 lớn hơn Stationery = 1), gây sai lệch trọng số trong mô hình.

# --- CÂU 5: Phân tích doanh thu ---
print("\n--- CÂU 5 ---")
clean_df['Revenue'] = clean_df['Quantity'] * clean_df['UnitPrice'] * (1 - clean_df['Discount'])
no_outliers_df = no_outliers_df.copy()
no_outliers_df['Revenue'] = no_outliers_df['Quantity'] * no_outliers_df['UnitPrice'] * (1 - no_outliers_df['Discount'])

rev_all = clean_df['Revenue'].sum()
rev_clean = no_outliers_df['Revenue'].sum()
diff_percent = ((rev_clean - rev_all) / rev_all) * 100
print(f"Tổng doanh thu ban đầu: {rev_all:,.2f}")
print(f"Tổng doanh thu sau khi loại ngoại lai: {rev_clean:,.2f}")
print(f"Chênh lệch: {diff_percent:.2f}%")

rev_by_product = clean_df.groupby('Product')['Revenue'].sum().reset_index().sort_values(by='Revenue', ascending=False)
rev_by_city = clean_df.groupby('City')['Revenue'].sum().reset_index().sort_values(by='Revenue', ascending=False)

clean_df['Month'] = clean_df['OrderDate'].dt.to_period('M').astype(str)
rev_by_month = clean_df.groupby('Month')['Revenue'].sum().reset_index()

print("Doanh thu theo Product:\n", rev_by_product)
print("Doanh thu theo City:\n", rev_by_city)
print("Doanh thu theo tháng:\n", rev_by_month)

# Lưu file kết quả
clean_df.to_csv('stationery_clean.csv', index=False)
with pd.ExcelWriter('stationery_report.xlsx') as writer:
    clean_df.to_excel(writer, sheet_name='dữ liệu sạch', index=False)
    rev_by_product.to_excel(writer, sheet_name='doanh thu theo sản phẩm', index=False)
    rev_by_city.to_excel(writer, sheet_name='doanh thu theo thành phố', index=False)
    rev_by_month.to_excel(writer, sheet_name='doanh thu theo tháng', index=False)
print("Đã xuất file thành công!")

# Nhận xét
# Dữ liệu ban đầu có hiện tượng phân mảnh chữ hoa/thường và khoảng trắng cần chuẩn hóa.
# Các đơn hàng có số lượng quá lớn (ngoại lai) ảnh hưởng lớn đến giá trị tổng doanh thu.
# Sản phẩm mang lại doanh thu cao nhất tập trung vào các mặt hàng sách học tập và dụng cụ cơ bản.
# Doanh thu theo tháng có sự biến động rõ rệt giữa các quý.
# Các thành phố lớn (như Hà Nội, TP.HCM) chiếm tỷ trọng doanh thu cao.