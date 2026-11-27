# Đề bài: Nhập số điện thoại 10 số. In ra số đã che 4 chữ số ở giữa bằng ****.
import re
sdt = input("Nhập số điện thoại (10 chữ số): ")
if re.fullmatch(r'0\d{9}', sdt):
    sdt_che = re.sub(r'(\d{3})\d{4}(\d{3})', r'\1****\2', sdt)
    print(f"Số điện thoại đã che: {sdt_che}")
else:
    print("Số điện thoại không hợp lệ.")