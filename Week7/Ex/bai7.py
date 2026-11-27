# Nhập một câu chứa các ngày dạng dd/mm/yyyy. In ra câu với các ngày đã đổi
# sang dạng yyyy-mm-dd.

import re
date = input("Nhập câu có chứa các ngày dạng dd/mm/yyyy: ")
print(re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', date)) # 2026-11-20
