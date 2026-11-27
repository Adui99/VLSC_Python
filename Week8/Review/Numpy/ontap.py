# Bài 1 – Tạo và mô tả mảng số nguyên
# Yêu cầu: Tạo một mảng gồm 15 số nguyên liên tiếp từ 5 đến 19. Hãy xác định số chiều, hình
# dạng, số phần tử và kiểu dữ liệu của mảng.

import numpy as np

arr1 = np.arange(5, 20)

print("==== Bai 1 ====")
print("Mang:", arr1)
print("So chieu (ndim):", arr1.ndim)
print("Hinh dang (shape):", arr1.shape)
print("So phan tu (size):", arr1.size)
print("Kieu du lieu (dtype):", arr1.dtype)

# Bài 2 – Truy cập phần tử và slicing
# Yêu cầu: Cho mảng gồm các số từ 10 đến 29. Hãy lấy phần tử đầu tiên, phần tử cuối cùng, 5
# phần tử đầu, 5 phần tử cuối và các phần tử ở vị trí chẵn.
# Gợi ý: Chú ý chỉ số bắt đầu từ 0. Phân biệt chỉ số đơn với slicing; xác định bước nhảy khi cần lấy vị
# trí cách nhau.

arr2 = np.arange(10, 30)

print("==== Bai 2 ====")
print("Phan tu dau tien:", arr2[0])
print("Phan tu cuoi cung:", arr2[-1])
print("5 phan tu dau:", arr2[:5])
print("5 phan tu cuoi:", arr2[-5:])
print("Vi tri chan:", arr2[::2])

# Bài 3 – Tính toán trên mảng
# Yêu cầu: Cho một mảng điểm: 6.5, 7.0, 8.5, 9.0, 5.5, 7.5. Hãy cộng mỗi điểm thêm 0.5, sau đó
# tính tổng và điểm trung bình.
# Gợi ý: Thay vì duyệt từng phần tử, hãy nghĩ đến phép toán áp dụng đồng thời lên toàn mảng. Chú
# ý nếu điểm vượt quá 10 thì cần xử lý theo yêu cầu.

print("==== Bai 3 ====")

scores = np.array([6,5, 7.0, 8.5, 9.0, 5.5, 7.5])

updated_scores = np.clip(scores + 0.5, 0.0, 10.0) # cong va gioi han 2 dau
total_score = np.sum(updated_scores)
mean_score = np.mean(updated_scores)

print("Diem ban dau:", scores)
print("Diem sau khi cong:", updated_scores)
print("Tong diem:", total_score)
print("Diem trung binh:", round(mean_score, 2)) # lam tron 2 chu so thap phan

# Bài 4 – Thống kê dữ liệu
# Yêu cầu: Tạo mảng chứa nhiệt độ trong 10 ngày. Hãy tìm nhiệt độ thấp nhất, cao nhất, trung
# bình và độ lệch chuẩn.
# Gợi ý: Chọn các hàm thống kê phù hợp. Trước khi tính, xác định dữ liệu đầu vào là mảng số và hiểu
# ý nghĩa từng chỉ số thống kê.

print("==== Bai 4 ====")

temps = np.array([29.5, 31.0, 32.5, 30.0, 28.5, 33.0, 31.5, 29.0, 30.5, 32.0])

nd_thap_nhat = np.min(temps)
nd_cao_nhat = np.max(temps)
nd_trung_binh = np.mean(temps)
do_lech_chuan = np.std(temps)

print("Mang nhiet do trong 10 ngay:", temps)
print("Nhiet do thap nhat:", nd_thap_nhat)
print("Nhiet do cao nhat:", nd_cao_nhat)
print("Nhiet do trung binh:", nd_trung_binh)
print("Do lech chuan:", round(do_lech_chuan, 2))

# Bài 5 – Mảng 2 chiều và truy cập
# Yêu cầu: Tạo ma trận 3 hàng, 4 cột chứa các số từ 1 đến 12. Hãy lấy phần tử ở hàng 2 cột 3,
# hàng đầu tiên, cột cuối cùng và một vùng con 2×2.
# Gợi ý: Làm rõ quy ước chỉ số 0-based. Khi truy cập ma trận, cần chỉ định chỉ số hàng và cột; khi lấy
# vùng, xác định khoảng chỉ số cho cả hai chiều.

print("==== Bai 5 ====")

mat = np.arange(1, 13).reshape(3, 4)

phan_tu_h2_c3 = mat[2, 3]
hang_dau_tien = mat[0, :]
cot_cuoi_cung = mat[:, -1]
vung_con_2x2 = mat[0:2, 1:3]

print("Ma trận 3x4:\n", mat)
print("Phần tử hàng 2 cột 3 (chỉ số 0-based):", phan_tu_h2_c3)
print("Hàng đầu tiên:", hang_dau_tien)
print("Cột cuối cùng:", cot_cuoi_cung)
print("Vùng con 2x2:\n", vung_con_2x2)

# Bài 6 – Reshape
# Yêu cầu: Tạo mảng 1 chiều gồm 24 số. Chuyển thành ma trận 4×6, sau đó chuyển thành ma
# trận 3×8. Hãy kiểm tra shape sau mỗi lần chuyển.
# Gợi ý: Reshape chỉ đổi cấu trúc, không thêm hoặc bớt phần tử. Kiểm tra tích các kích thước mới
# bằng tổng số phần tử ban đầu.

print("==== Bai 6 ====")

arr6 = np.arange(24)
print("Shape ban dau:", arr6.shape)

mat_4x6 = arr6.reshape(4, 6)
print("Shape sau khi chuyen 4 x 6:", mat_4x6.shape)

mat_3x8 = arr6.reshape(3, 8)
print("Shape sau khi chuyen 3 x 8:", mat_3x8.shape)

# Bài 7 – Lọc dữ liệu bằng điều kiện
# Yêu cầu: Cho mảng điểm của 12 sinh viên. Hãy lọc ra các điểm từ 8 trở lên, các điểm dưới 5 và
# các điểm nằm trong khoảng 6 đến dưới 8.
# Gợi ý: Tạo điều kiện Boolean cho từng tiêu chí. Khi kết hợp nhiều điều kiện, cần dùng toán tử logic
# phù hợp và đặt từng điều kiện trong ngoặc.

scores = np.array([8.5, 4.0, 6.5, 7.8, 9.0, 3.5, 6.0, 8.0, 5.2, 7.9, 4.8, 6.7])

diem_gioi = scores[scores >= 8]
diem_yeu = scores[scores < 5]
diem_kha = scores[(scores >= 6) & (scores < 8)]
diem_trung_binh = scores[(scores >= 5) & (scores < 6)]

print("==== Bai 7 ====")
print("Mang diem 12 sinh vien:", scores)
print("Diem gioi:", diem_gioi)
print("Diem kha:", diem_kha)
print("Diem trung binh:", diem_trung_binh)
print("Diem yeu:", diem_yeu)

# Bài 8 – Tính toán theo axis
# Yêu cầu: Tạo ma trận điểm gồm 4 sinh viên và 3 môn học. Hãy tính tổng điểm từng sinh viên,
# điểm trung bình từng sinh viên và điểm trung bình từng môn.
# Gợi ý: Xác định kết quả cần giữ lại chiều nào. Tổng/mean theo axis=1 thường cho kết quả theo
# từng hàng; theo axis=0 cho kết quả theo từng cột.

print("==== Bai 8 ====")

# Ma trận 4 hàng (sinh viên) x 3 cột (môn học)
scores = np.array([
    [8.0, 7.5, 9.0],
    [6.5, 7.0, 6.0],
    [9.0, 8.5, 8.0],
    [5.5, 6.5, 7.0]
])

# axis : 0 => hang / 1 => cot
tong_tung_sv = np.sum(scores, axis=1)
tb_tung_sv = np.mean(scores, axis=1)
tb_tung_mon = np.mean(scores, axis=0)

print("Ma trận điểm (4x3):\n", scores)
print("Tổng điểm từng sinh viên (axis=1):", tong_tung_sv)
print("Điểm trung bình từng sinh viên (axis=1):", np.round(tb_tung_sv, 2))
print("Điểm trung bình từng môn (axis=0):", np.round(tb_tung_mon, 2))

# Bài 9 – Ghép và tách mảng
# Yêu cầu: Tạo hai mảng dữ liệu của hai nhóm sinh viên. Hãy ghép thành một mảng chung, sau đó
# tách thành hai phần có số phần tử bằng nhau.
# Gợi ý: Kiểm tra các mảng có cùng chiều và kích thước phù hợp với thao tác ghép. Với thao tác
# tách, xác định số phần hoặc vị trí tách.

print("==== Bai 9 ====")

nhom_1 = np.array([7.5, 8.0, 6.5, 9.0])
nhom_2 = np.array([8.5, 7.0, 6.0, 8.0])

# Kiểm tra số chiều trước khi ghép
assert nhom_1.ndim == nhom_2.ndim, "Hai mảng cần có cùng số chiều"

mang_chung = np.concatenate((nhom_1, nhom_2))

# Tách thành 2 phần có số phần tử bằng nhau (8 phần tử -> mỗi phần 4 phần tử)
phan_1, phan_2 = np.split(mang_chung, 2)

print("Nhóm 1:", nhom_1, "| shape:", nhom_1.shape)
print("Nhóm 2:", nhom_2, "| shape:", nhom_2.shape)
print("Mảng chung:", mang_chung, "| shape:", mang_chung.shape)
print("Phần 1:", phan_1)
print("Phần 2:", phan_2)

# Bài 10 – Bài toán tổng hợp: phân tích điểm
# Yêu cầu: Cho ma trận điểm 5 sinh viên × 4 môn. Hãy tìm điểm trung bình từng sinh viên, điểm
# trung bình từng môn, sinh viên có điểm trung bình cao nhất và số điểm dưới 5.
# Gợi ý: Kết hợp tạo mảng, thống kê theo axis, lọc Boolean và xác định vị trí giá trị lớn nhất. Chia bài
# toán thành các bước nhỏ, kiểm tra kết quả từng bước.

print("==== Bai 10 ====")

# Ma trận điểm: 5 sinh viên (hàng) x 4 môn học (cột)
scores = np.array([
    [8.0, 7.5, 9.0, 8.5],
    [6.0, 5.5, 7.0, 6.5],
    [9.0, 9.5, 8.5, 9.0],
    [4.5, 6.0, 5.0, 4.0],
    [7.5, 8.0, 7.0, 7.5]
])

# 1. Điểm trung bình từng sinh viên (gộp ngang theo cột -> axis=1)
tb_tung_sv = np.mean(scores, axis=1)

# 2. Điểm trung bình từng môn (gộp dọc theo hàng -> axis=0)
tb_tung_mon = np.mean(scores, axis=0)

# 3. Sinh viên có điểm trung bình cao nhất
idx_sv_cao_nhat = np.argmax(tb_tung_sv)
diem_tb_cao_nhat = tb_tung_sv[idx_sv_cao_nhat]

# 4. Lọc các điểm dưới 5 và đếm số lượng
cac_diem_duoi_5 = scores[scores < 5]
so_diem_duoi_5 = np.sum(scores < 5)

print("Ma trận điểm (5x4):\n", scores)
print("Điểm trung bình từng sinh viên:", np.round(tb_tung_sv, 2))
print("Điểm trung bình từng môn:", np.round(tb_tung_mon, 2))
print(
    f"SV điểm TB cao nhất: chỉ số {idx_sv_cao_nhat} "
    f"(SV thứ {idx_sv_cao_nhat + 1}), điểm TB = {diem_tb_cao_nhat:.2f}"
)
print("Các điểm dưới 5:", cac_diem_duoi_5)
print("Số điểm dưới 5:", so_diem_duoi_5)
