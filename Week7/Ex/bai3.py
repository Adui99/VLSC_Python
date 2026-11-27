# Nhập MSSV. MSSV hợp lệ khi gồm đúng 10 chữ số. In ra “Hợp lệ” hoặc “Không
# hợp lệ”.

import re

def kiem_tra_mssv(s):
    return re.fullmatch(r'\d{10}', s) is not None

mssv = input("Nhập MSSV (10 chữ số): ")
if kiem_tra_mssv(mssv):
    print("Hợp lệ")
else:
    print("Không hợp lệ")