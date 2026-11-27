# Nhập một chuỗi có nhiều khoảng trắng thừa. In ra chuỗi đã chuẩn hóa: giữa các
# từ chỉ còn một dấu cách, không có khoảng trắng ở đầu và cuối.

import re
s = input("Nhập chuỗi có nhiều khoảng trắng thừa: ")
s = re.sub(r'\s+', ' ', s)
print(f"Chuỗi đã chuẩn hóa: {s}")