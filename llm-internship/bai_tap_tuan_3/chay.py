# import numpy as np

# TU_DIEN = ["nghỉ", "học", "thi", "thư", "viện"]

# def thanh_vector(cau):
#     cac_tu = cau.lower().split()        # tách câu thành danh sách từ

#     vector = []                         # danh sách rỗng để chứa kết quả
#     for tu in TU_DIEN:                  # đi qua từng từ trong từ điển
#         so_lan = cac_tu.count(tu)       # đếm từ đó xuất hiện mấy lần trong câu
#         vector.append(so_lan)           # thêm số đếm vào cuối danh sách
#     return vector

# def cosine(a, b):
#     return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# a = thanh_vector("nghỉ học thì cấm thi")
# b = thanh_vector("nghỉ học nhiều có được thi không")
# c = thanh_vector("thư viện mở cửa")
# print(a, b, c)
# print(cosine(a, b), cosine(a, c))

import re
import numpy as np

cac_cau = [
    "Vắng mặt trên 20% số tiết thì bị cấm thi.",
    "Học phí được đóng theo từng học kỳ.",
    "Thư viện mở cửa từ 7 giờ 30.",
]

def tach_tu(cau):
    return re.findall(r"\w+", cau.lower())      # tách từ, bỏ dấu câu

# 1. Tự làm từ điển từ tài liệu
tu_dien = []
for cau in cac_cau:
    for tu in tach_tu(cau):
        if tu not in tu_dien:
            tu_dien.append(tu)

# 2. Tự viết hàm đổi câu thành vector
def thanh_vector(cau):
    cac_tu = tach_tu(cau)
    v = np.array([cac_tu.count(tu) for tu in tu_dien], dtype=float)
    do_dai = np.linalg.norm(v)
    return v / do_dai if do_dai > 0 else v

vector = np.array([thanh_vector(c) for c in cac_cau])

# 3. Đổi câu hỏi thành vector
v = thanh_vector("Mấy giờ tôi mượn sách được?")

# Phần chấm điểm: giống hệt bản có framework
diem = vector @ v
print(diem)
print("Câu gần nhất:", cac_cau[diem.argmax()])

