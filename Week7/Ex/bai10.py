import re

password = input()
errors = []

if len(password) < 8:
    errors.append("Phải có ít nhất 8 ký tự")

if not re.search(r"\d", password):
    errors.append("Thiếu chữ số")

if not re.search(r"[A-Z]", password):
    errors.append("Thiếu chữ in hoa")

if not errors:
    print("Mật khẩu hợp lệ")
else:
    for err in errors:
        print(f"- {err}")