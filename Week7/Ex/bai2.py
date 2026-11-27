# Nhập một câu. Tìm tất cả các số nguyên trong câu, 
# in ra danh sách các số và tổng của chúng.

import re

sentence = input()
numbers = [int(x) for x in re.findall(r"\d+", sentence)]
total = sum(numbers)

print(f"Các số: {numbers}")
print(f"Tổng: {total}")

# s1: Năm 2026 lớp có 40 bạn
# s2: Có 3 táo, 12 cam và 5 lê