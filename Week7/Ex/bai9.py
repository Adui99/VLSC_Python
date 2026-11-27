# Nhập một câu. In ra danh sách các từ và số lượng từ (bỏ qua dấu câu và khoảng
# trắng thừa)

import re

sentence = input()
words = re.findall(r"\w+", sentence)

print(words)
print(f"Số từ: {len(words)}")