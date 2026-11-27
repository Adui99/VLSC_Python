# Nhập một đoạn văn bản. In ra các email có trong đó, mỗi email một dòng. Nếu
# không có thì in thông báo.

import re
s = input("Nhập đoạn văn bản có chứa các email: ")
emails = re.findall(r'\w+@\w+\.\w+', s)
if emails:
    print("Các email tìm thấy:")
    for email in emails:
        print(email)
else:
    print("Không tìm thấy email nào.")
    