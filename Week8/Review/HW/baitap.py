import numpy as np

### BÀI 1
# Dữ liệu doanh số 12 tháng (đơn vị: triệu đồng)
doanh_so = np.array([120, 135, 150, 128, 160, 175, 190, 185, 170, 155, 165, 200])

print("=== BÀI 1 ===")

# a) Thông tin cơ bản của mảng
print("=== a) Thông tin mảng ===")
print("Số chiều (ndim):", doanh_so.ndim)
print("Hình dạng (shape):", doanh_so.shape)
print("Số phần tử (size):", doanh_so.size)
print("Kiểu dữ liệu (dtype):", doanh_so.dtype)

# b) Tháng có doanh số cao nhất và thấp nhất (đổi chỉ số +1 thành tháng 1..12)
idx_max = np.argmax(doanh_so)
idx_min = np.argmin(doanh_so)
print("\n=== b) Cao nhất / Thấp nhất ===")
print(f"Tháng cao nhất: Tháng {idx_max + 1} ({doanh_so[idx_max]} triệu)")
print(f"Tháng thấp nhất: Tháng {idx_min + 1} ({doanh_so[idx_min]} triệu)")

# c) Trung bình, độ lệch chuẩn và các tháng lớn hơn trung bình
dt_tb = np.mean(doanh_so)
do_lech_chuan = np.std(doanh_so)
thang_tren_tb = np.where(doanh_so > dt_tb)[0] + 1
print("\n=== c) Trung bình và độ lệch chuẩn ===")
print(f"Doanh số trung bình: {dt_tb:.2f} triệu")
print(f"Độ lệch chuẩn: {do_lech_chuan:.2f} triệu")
print("Các tháng lớn hơn trung bình:", thang_tren_tb.tolist())

# d) Chênh lệch so với tháng liền trước và số tháng giảm
chenh_lech = np.diff(doanh_so)  # doanh_so[i] - doanh_so[i-1]
so_thang_giam = np.sum(chenh_lech < 0)
print("\n=== d) Chênh lệch từng tháng so với tháng trước ===")
for i, cl in enumerate(chenh_lech, start=2):
    print(f"Tháng {i} so với tháng {i - 1}: {cl:+d} triệu")
print("Số tháng có doanh số giảm:", int(so_thang_giam))

# e) Ma trận 4x3 theo quý, tổng từng quý và quý cao nhất
ma_tran_quy = doanh_so.reshape(4, 3)
tong_quy = np.sum(ma_tran_quy, axis=1)
quy_cao_nhat = np.argmax(tong_quy) + 1
print("\n=== e) Tổng doanh số theo quý ===")
for q, tong in enumerate(tong_quy, start=1):
    print(f"Quý {q}: {tong} triệu")
print(f"Quý có doanh số cao nhất: Quý {quy_cao_nhat} ({tong_quy[quy_cao_nhat - 1]} triệu)")

### BÀI 2
import re

van_ban = """Liên hệ phòng Đào tạo: 0912345678 hoặc 028.3836.4954 (máy bàn).
Hotline tuyển sinh: 0987 654 321. Zalo hỗ trợ: 0358123456.
Các số tham khảo khác: 091234567, 09123456789, 1912345678, 0212345678.
Hạn nộp hồ sơ: 15-12-2026, hạn bổ sung: 05-01-2027.
Mã lớp: 71K29CNTT04, 72K27KTPM01, 71k29cntt04, 7K29CNTT4, 70K25QTKD12."""

print("=== BÀI 2 ===")

# a) Trích xuất SĐT di động hợp lệ (10 số: 0 + [35789] + 8 số, viết liền hoặc 4-3-3) và chuẩn hóa liền
pattern_sdt = re.compile(r"\b0[35789](?:\d{8}|\d{2} \d{3} \d{3})\b")
sdt_chuan_hoa = [sdt.replace(" ", "") for sdt in pattern_sdt.findall(van_ban)]
print("=== a) Số điện thoại di động hợp lệ (đã chuẩn hóa) ===")
print(sdt_chuan_hoa)

# b) Kiểm tra từng mã lớp sau từ "Mã lớp:" và tách thành phần nếu hợp lệ
phan_ma_lop = re.search(r"Mã lớp:\s*(.+?)\.", van_ban).group(1)
ds_ma_lop = [ma.strip() for ma in phan_ma_lop.split(",")]
pattern_lop = re.compile(r"^(\d{2})K(\d{2})([A-Z]{2,6})(\d{2})$")

print("\n=== b) Kiểm tra mã lớp ===")
for ma in ds_ma_lop:
    m = pattern_lop.fullmatch(ma)
    if m:
        khoa, nien_khoa, nganh, stt = m.groups()
        print(f"{ma}: Hợp lệ | Khóa: {khoa} (K{nien_khoa}) | Mã ngành: {nganh} | STT lớp: {stt}")
    else:
        print(f"{ma}: Không hợp lệ")

# c) Chuyển ngày dd-mm-yyyy thành dd/mm/yyyy, giữ nguyên phần còn lại
van_ban_moi = re.sub(r"\b(\d{2})-(\d{2})-(\d{4})\b", r"\1/\2/\3", van_ban)
print("\n=== c) Văn bản sau khi đổi định dạng ngày ===")
print(van_ban_moi)

### BÀI 3

du_lieu = """SV001 | Nguyen Van An | Toan:
8.5; Ly:
7.0;
Hoa: 6.5
SV002 | Tran Thi Binh | Toan:
9.0; Ly:
8.5;
Hoa: 9.5
SV003 | Le Minh Chau | Toan:
4.5; Ly:
5.0; Hoa: 6.0
SV004 | Pham Quoc Duy | Toan: 7.5; Ly: 4.0; Hoa: 8.0
SV05 Hoang Gia Huy | Toan:
8.0; Ly:
7.5;
Hoa: 7.0
SV006  Vo Thanh Ha |
Toan: 10.5; Ly:
6.0;
Hoa: 7.5
SV007 | Dang Ngoc Lan
| Toan:
6.0; Ly:
6.5
SV008 | Bui Thu Trang | Toan:
7.0; Ly:
9.0; Hoa: 8.5"""

# Gộp các dòng bị xuống dòng thành từng bản ghi bắt đầu bằng SV...
dong_list = re.findall(r"(?:^|\n)(SV\S*[\s\S]*?)(?=\nSV\S*|\Z)", du_lieu.strip())

# \d+(?:\.\d)? khớp số nguyên hoặc số có tối đa 1 chữ số thập phân
diem_pat = r"\d+(?:\.\d)?"
mau_dong = re.compile(
    rf"^(SV\d{{3}})\s*\|\s*([A-Za-z\s]+?)\s*\|\s*"
    rf"Toan:\s*({diem_pat});\s*Ly:\s*({diem_pat});\s*Hoa:\s*({diem_pat})$"
)

ma_ds, ten_ds, diem_ds = [], [], []

print("=== BÀI 3 ===")

# a) Kiểm tra định dạng từng dòng
for d in dong_list:
    d_gon = d.strip()
    m = mau_dong.fullmatch(d_gon)
    if m:
        ma, ten, t, l, h = m.groups()
        ma_ds.append(ma)
        ten_ds.append(re.sub(r"\s+", " ", ten.strip()))  # Chuẩn hóa khoảng trắng tên
        diem_ds.append([float(t), float(l), float(h)])
    else:
        print("a) Sai định dạng (bỏ qua):", re.sub(r"\s+", " ", d_gon))

# b) Tạo ma trận điểm và loại SV có điểm ngoài [0, 10]
arr = np.array(diem_ds, dtype=float)
hop_le = np.all((arr >= 0) & (arr <= 10), axis=1)

for i in range(len(hop_le)):
    if not hop_le[i]:
        print(f"b) Loại {ma_ds[i]} - {ten_ds[i]} (điểm ngoài 0..10)")

ma_ok = [ma_ds[i] for i in range(len(hop_le)) if hop_le[i]]
ten_ok = [ten_ds[i] for i in range(len(hop_le)) if hop_le[i]]
diem_ok = arr[hop_le]

# c) Điểm trung bình từng SV, từng môn và SV cao nhất
dtb_sv = np.round(np.mean(diem_ok, axis=1), 2)
dtb_mon = np.round(np.mean(diem_ok, axis=0), 2)
top = int(np.argmax(dtb_sv))
print("c) ĐTB từng môn (Toán, Lý, Hóa):", dtb_mon.tolist())
print(f"c) SV cao nhất: {ma_ok[top]} - {ten_ok[top]} ({dtb_sv[top]:.2f})")

# d) Đếm số điểm < 5 và liệt kê SV có ít nhất 1 môn < 5
print("d) Tổng số điểm < 5:", int(np.sum(diem_ok < 5)))
co_duoi_5 = np.any(diem_ok < 5, axis=1)
sv_duoi_5 = [f"{ma_ok[i]} - {ten_ok[i]}" for i in range(len(ma_ok)) if co_duoi_5[i]]
print("d) SV có môn < 5:", sv_duoi_5)

# e) Xếp loại và in bảng kết quả
dk = [dtb_sv >= 8.0, (dtb_sv >= 6.5) & (dtb_sv < 8.0), (dtb_sv >= 5.0) & (dtb_sv < 6.5)]
loai = np.select(dk, ["Giỏi", "Khá", "Trung bình"], default="Yếu")

print("\ne) Bảng xếp loại:")
for i in range(len(ma_ok)):
    print(f"{ma_ok[i]} | {ten_ok[i]:<15} | {dtb_sv[i]:>4.2f} | {loai[i]}")