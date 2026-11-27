import re

# s1 = Lop CNTT 2026 co 45 sinh vien
# s2 = Khong co so nao
# s3 = A1B2C3
s = input()
count = len(re.findall(r"\d", s))
print(f"Số chữ số: {count}")