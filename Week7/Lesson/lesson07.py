import re

# print(r'\b')

# print(re.search(r'python', 'i love python'))

kq = re.search(r"meo", "Con meo den")
print(kq.group()) # tra ve cai chuoi tim dc
print(kq.span()) # tra ve vi tri cua chuoi tim dc
if kq:
    print("Tim thay")
else:
    print("Khong tim thay")

# Lop ky tu: \d, \w, \s
# \d la 1 chu so, findall la tim tat ca trong chuoi va tra ve 1 list
print(re.findall(r'\d', "Nam 2026"))
# \d+ la 1 day so lien nhau
print(re.findall(r"\d+", "Toi 20 tuoi, cao 170 cm"))
# \w+ de lay tung tu (khong ke dau cach va dau cau, ky tu dac biet)
print(re.findall(r"\w+", "I love, python!"))
# \W+ nguoc lai voi \w+
print(re.findall(r"\W+", "I love, python!"))
# \s de lay ra cac khoang trang
print(re.sub(r'\s', '_', "Lap trinh Python"))
# . la bat ky ky tu nao
print(re.findall(r'c.t', 'cat cut ct coat'))

# Nhom tap ky tu [.....]
# tim nguyen am
print(re.findall(r'[aeiou]', 'Hello world'))
# khoang ky tu [a-z] / [A-Z] / [0-9]
print(re.findall(r'[a-z]', 'Hoc Python Tai VLSC'))
print(re.findall(r'[A-Z]', 'Hoc Python Tai VLSC'))
print(re.findall(r'[0-9]', 'Hoc Python Tai VLSC 2026'))
# phu dinh [^...] de giu lai cac sdt
print(re.sub(r'[^0-9]', '', 'SDT: 0987-654-321'))
# luong tu (lap bao nhieu lan)
# vd: * va + khac nhau ntn * => bat buoc co the khong, + => bat buoc phai co it nhat 1 lan
print(re.findall(r'ab*', 'a ab abb'))
print(re.findall(r'ab+', 'a ab abb'))
# ? co cung dc, k co cung dc
print(re.findall(r'colou?r', 'color colour'))
# {n} la dung n lan
print(re.findall(r'\d{4}', "Sinh nam 2005, tot nghiep 2027"))
# {n,m} la tu n den m lan
print(re.findall(r'\d{2,3}', '5 47 123 9'))
# Vi tri ^, $, \b
s = 'Xin chao'
print(re.search(r'^Xin', s)) # bat dau bang Xin
print(re.search(r'^chao', s)) # khong bat dau bang chao
print(re.search(r'chao$', s)) # ket thuc bang chao
# \b tim nguyen 1 tu
s = 'on one gone on'
print(re.findall(r'on', s))
print(re.findall(r'\bon\b', s))
# hoac | va nhom ()
print(re.findall(r'cho | meo', 'Nha toi co 1 con cho va 1 con meo'))
# nhom () de lay tung phan
kq = re.search(r'(\w+)@(\w+)\.com', 'Email: adui@gmail.com')
print(kq.group())
print(kq.group(1))
print(kq.group(2))
# tach ngay thang nam
kq = re.search(r'(\d{2})/(\d{2})/(\d{4})', 'Hom nay la ngay 20/11/2026')
print(kq.group())
ngay, thang, nam = kq.groups()
print(ngay, thang, nam)
# cac ham thuong dung
s = 'abc123'
print(re.match(r'\d+', s)) # xet tu dau chuoi
print(re.search(r'\d+', s)) # xet ca chuoi
print(re.fullmatch(r'\d+', s)) # xet ca chuoi phai la so
print(re.fullmatch(r'\w+', s)) # xet ca chuoi phai la ky tu hoac so
# sub => de thay the
print(re.sub(r'\d', '*', ' Ma Pin: 1234'))
# sub co the xoa cac khoang trang thua
s = 'Xin   chao   cac  ban'
print(re.sub(r'\s+',' ', s))
# split => de tach nhieu dau
print(re.split(r'[,:]', 'Tao,cam:xoai'))


# Kiem tra mssv 10 chu so
def kiem_tra_mssv(s):
    return re.fullmatch(r'\d{10}', s) is not None

print(kiem_tra_mssv('1234567890')) # True
print(kiem_tra_mssv('123456789')) # False
print(kiem_tra_mssv('123456789a')) # False
print(kiem_tra_mssv('')) # False

# Kiem tra sdt
def kiem_tra_sdt(s):
    return re.fullmatch(r'0\d{9}', s) is not None

print(kiem_tra_sdt('0123456789')) # True
print(kiem_tra_sdt('1234567890')) # False

# Lay ra cac email trong chuoi
text = "Lien he: adui@gmail.com hoac khoabug@gmail.com"
print(re.findall(r'\S+@\S+', text)) # \S la khong phai khoang trang

# doi dinh dang ngay dd/mm/yyyy sang yyyy-mm-dd
def doi_dinh_dang_ngay(s):
    kq = re.search(r'(\d{2})/(\d{2})/(\d{4})', s)
    if kq:
        ngay, thang, nam = kq.groups()
        return f"{nam}-{thang}-{ngay}"
    return None

print(doi_dinh_dang_ngay('20/11/2026')) # 2026-11-20
# print(re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', '20/11/2026')) # 2026-11-20

# Dem so tu trong cau
cau = "Python la ngon ngu de hoc!"
tu = re.findall(r'\w+', cau)
print(tu)
print(len(tu))
