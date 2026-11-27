# Bài 1 – Kiểm tra mã sinh viên
# Yêu cầu: Mã sinh viên hợp lệ gồm đúng 10 chữ số. Hãy xây dựng mẫu kiểm tra và thử với chuỗi
# đủ 10 số, thiếu số, thừa số và có chứa chữ.
# Gợi ý: Xác định ký tự được phép là chữ số; xác định độ dài chính xác; dùng cách kiểm tra toàn
# chuỗi thay vì chỉ tìm một đoạn hợp lệ.
import re

pattern_mssv = re.compile(r"^\d{10}$") # mssv phai chua 10 chu so
test_cases_mssv = ["2500114656", "250011465", "25001146567", "250011465a"]

print("==== Bài 1 ====")
for s in test_cases_mssv:
    print(f"{s!r} -> {bool(pattern_mssv.fullmatch(s))}")

# Bài 2 – Kiểm tra số điện thoại Việt Nam
# Yêu cầu: Kiểm tra số điện thoại có 10 chữ số và bắt đầu bằng 0. Thử các trường hợp hợp lệ, thiếu
# chữ số, bắt đầu bằng số khác 0 và có dấu cách.
# Gợi ý: Xây dựng mẫu cho ký tự đầu tiên riêng biệt, sau đó quy định số lượng chữ số còn lại. Quyết
# định rõ có cho phép khoảng trắng hay dấu gạch nối không.

pattern_sdt = re.compile(r"0\d{9}") # bat dau tu so 0 va 9 chu so con lai
test_cases_sdt = ["0912345678", "091234567", "1912345678", "0912 345 678"]

print("==== Bài 2 ====")
for s in test_cases_sdt:
    print(f"{s!r} -> {bool(pattern_sdt.fullmatch(s))}")

# Bài 3 – Trích xuất email
# Yêu cầu: Từ một đoạn văn chứa nhiều địa chỉ email, hãy trích xuất tất cả email có dạng
# tên@miền và phần miền có đuôi như .com, .edu hoặc .vn.
# Gợi ý: Chia mẫu thành các phần: tên trước @, ký tự @, tên miền và phần đuôi. Dùng hàm tìm tất
# cả kết quả; tránh mẫu quá rộng.

text_email = (
    "Liên hệ support@ktd.vn, phongdaotao@school.edu.vn, "
    "khoa@gmail.com; bỏ qua test@domain.org."
)
emails = re.findall(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(?:com|edu|vn)\b",
    text_email,
)

print("==== Bài 3 ====")
print("Danh sách email:", emails)

# Bài 4 – Kiểm tra mật khẩu
# Yêu cầu: Mật khẩu hợp lệ có độ dài từ 8 đến 16 ký tự, phải có ít nhất một chữ hoa, một chữ
# thường và một chữ số. Hãy xác định cách kiểm tra.
# Gợi ý: Độ dài là một điều kiện; sự xuất hiện của chữ hoa, chữ thường và số là các điều kiện độc lập.
# Có thể kiểm tra từng yêu cầu bằng nhiều mẫu hoặc cách tiếp cận phù hợp.

def kiem_tra_mat_khau(pw: str) -> bool:
    return bool(
        re.fullmatch(r".{8,16}", pw)
        and re.search(r"[A-Z]", pw)
        and re.search(r"[a-z]", pw)
        and re.search(r"\d", pw)
    )

test_cases_pw = ["Abcdef12", "short1A", "a" * 17 + "1B", "abcdef12", "ABCDEF12", "Abcdefgh"]

print("==== Bài 4 ====")
for pw in test_cases_pw:
    print(f"{pw!r} -> {kiem_tra_mat_khau(pw)}")

# Bài 5 – Trích xuất ngày tháng
# Yêu cầu: Từ văn bản, hãy trích xuất các ngày theo định dạng dd/mm/yyyy. Chỉ yêu cầu đúng cấu
# trúc hai chữ số ngày, hai chữ số tháng và bốn chữ số năm.
# Gợi ý: Dùng nhóm chữ số với độ dài cố định và ký tự phân cách / ở đúng vị trí. Bài này kiểm tra
# định dạng, chưa cần xác nhận ngày thực tế có tồn tại.

text_date = "Ngày lập: 27/11/2026, hạn chót: 01/12/2026; không khớp: 7/1/2026 hoặc 27-11-2026."
dates = re.findall(r"\b\d{2}/\d{2}/\d{4}\b", text_date)

print("==== Bài 5 ====")
print("Ngày trích xuất:", dates)

# Bài 6 – Tìm mã bưu chính hoặc mã số dạng số
# Yêu cầu: Trích xuất các mã gồm đúng 5 chữ số xuất hiện trong văn bản. Không lấy các chuỗi dài
# hơn 5 chữ số như một mã hợp lệ.
# Gợi ý: Cần phân biệt chuỗi 5 chữ số độc lập với đoạn con nằm trong một chuỗi số dài. Nghĩ đến
# điều kiện ranh giới trước và sau mã.

text_zip = "Mã bưu chính 70000 hợp lệ, dãy số 123456789 không hợp lệ, mã 10000 đúng, 1234 thiếu số."
codes_5 = re.findall(r"\b\d{5}\b", text_zip)

print("==== Bài 6 ====")
print("Mã 5 chữ số hợp lệ:", codes_5)


# Bài 7 – Chuẩn hóa khoảng trắng
# Yêu cầu: Trong một câu, thay nhiều khoảng trắng liên tiếp bằng một khoảng trắng; loại bỏ
# khoảng trắng ở đầu và cuối chuỗi.
# Gợi ý: Dùng mẫu mô tả một hoặc nhiều ký tự khoảng trắng để thay thế. Sau đó nghĩ đến thao tác
# riêng cho khoảng trắng đầu/cuối.

raw_text = "   Học   Python   và   Regular   Expression   "
normalized = re.sub(r"\s+", " ", raw_text).strip()

print("==== Bài 7 ====")
print("Trước:", raw_text)
print("Sau:", normalized)

# Bài 8 – Tách dữ liệu theo dấu phân cách
# Yêu cầu: Một chuỗi chứa danh sách tên, các mục được phân cách bởi dấu phẩy hoặc dấu chấm
# phẩy. Hãy tách chuỗi thành các mục riêng.
# Gợi ý: Xác định tập ký tự phân cách. Dùng chức năng tách theo mẫu; sau khi tách, cân nhắc loại
# bỏ khoảng trắng dư ở từng mục.

raw_names = "An, Bình; Chi,   Dũng ; Em"
names = [name.strip() for name in re.split(r"[,;]", raw_names)]

print("==== Bài 8 ====")
print("Danh sách sau khi tách:", names)

# Bài 9 – Kiểm tra tên người
# Yêu cầu: Tên chỉ gồm chữ cái và khoảng trắng; không chứa chữ số hoặc ký tự đặc biệt. Cho phép
# tên có nhiều từ nhưng không cho phép khoảng trắng ở đầu/cuối.
# Gợi ý: Xác định nhóm ký tự cho phép. Phải kiểm tra toàn chuỗi; quy định rõ có chấp nhận dấu
# tiếng Việt hay không và tránh khoảng trắng đầu/cuối.

pattern = r"[A-Za-zÀ-ỹ]+( [A-Za-zÀ-ỹ]+)*"
tests = ["Hoàng Khương Duy", "Nguyễn Văn An", " An", "An ", "Nguyễn  An", "Duy123", "Trần_An"]

for t in tests:
    print(f"{t!r} -> {bool(re.fullmatch(pattern, t))}")

# Bài 10 – Bài toán tổng hợp: phân tích log
# Yêu cầu: Cho các dòng log dạng: [2026-11-27 09:15:30] ERROR - User 2374802010 failed login.
# Hãy trích xuất thời gian, mức log, mã người dùng và nội dung thông báo.
# Gợi ý: Chia dòng thành các nhóm theo cấu trúc: timestamp trong ngoặc vuông, từ khóa mức log,
# mã số, phần nội dung còn lại. Dùng nhóm để trích xuất các trường; kiểm tra dòng đúng và dòng
# sai định dạng.

log_pattern = re.compile(
    r"^\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] "
    r"(?P<level>[A-Z]+) - User (?P<user_id>\d+) (?P<message>.+)$"
)

logs = [
    "[2026-11-27 09:15:30] ERROR - User 2374802010 failed login.",
    "[2026-11-27 09:22:10] INFO - User 1000234567 updated profile settings.",
    "[2026-11-27 09:30:00] WARN - User 9876543210 session timeout warning.",
    "2026-11-27 09:15:30 ERROR - User 2374802010 failed login.",
    "[2026-11-27 09:40:00] ERROR - Missing user id here.",
]

for line in logs:
    match = log_pattern.match(line)
    if match:
        print("Hợp lệ:", match.groupdict())
    else:
        print("Sai định dạng:", line)