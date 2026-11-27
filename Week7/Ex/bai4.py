# Số điện thoại hợp lệ khi có 10 chữ số và bắt đầu bằng số 0.

import re

def kiem_tra_sdt(s):
    return re.fullmatch(r'0\d{9}', s) is not None

sdt = input("Nhập số điện thoại (10 chữ số, bắt đầu bằng 0): ")
if kiem_tra_sdt(sdt):
    print("Hợp lệ")
else:
    print("Không hợp lệ")