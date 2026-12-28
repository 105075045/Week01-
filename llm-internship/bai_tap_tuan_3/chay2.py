# from sentence_transformers import SentenceTransformer

# # 1. Nạp model, làm một lần
# model = SentenceTransformer("intfloat/multilingual-e5-small")

# # 2. Đổi tài liệu thành vector
# cac_cau = [
#     "Vắng mặt trên 20% số tiết thì bị cấm thi.",
#     "Học phí được đóng theo từng học kỳ.",
#     "Thư viện mở cửa từ 7 giờ 30.",
# ]
# vector = model.encode(["passage: " + c for c in cac_cau], normalize_embeddings=True)

# # 3. Đổi câu hỏi thành vector
# v = model.encode("query: Mấy giờ tôi mượn sách được?", normalize_embeddings=True)

# # Phần của bạn: chấm điểm rồi lấy câu cao nhất
# diem = vector @ v
# print(diem)
# print("Câu gần nhất:", cac_cau[diem.argmax()])

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("intfloat/multilingual-e5-small")

cac_cau = [
    "Vắng mặt trên 20% số tiết thì bị cấm thi.",
    "Học phí được đóng theo từng học kỳ.",
    "Thư viện mở cửa từ 7 giờ 30.",
]
cau_hoi = "Mấy giờ tôi mượn sách được?"

# 1. Đổi từng đoạn tài liệu thành vector
cac_vector = []
for cau in cac_cau:
    vector_cau = model.encode("passage: " + cau, normalize_embeddings=True)
    cac_vector.append(vector_cau)

# 2. Đổi câu hỏi thành vector
vector_hoi = model.encode("query: " + cau_hoi, normalize_embeddings=True)

# 3. Hàm chấm điểm: nhân các số cùng vị trí rồi cộng lại
def cham_diem(a, b):
    tong = 0
    for i in range(len(a)):
        tong = tong + a[i] * b[i]
    return tong

# 4. Chấm điểm câu hỏi với từng đoạn
cac_diem = []
for vector_cau in cac_vector:
    diem = cham_diem(vector_cau, vector_hoi)
    cac_diem.append(diem)

# 5. Tìm vị trí của điểm cao nhất
vi_tri = 0
for i in range(len(cac_diem)):
    if cac_diem[i] > cac_diem[vi_tri]:
        vi_tri = i

# 6. In kết quả
for i in range(len(cac_cau)):
    print(round(float(cac_diem[i]), 3), cac_cau[i])
print("Câu gần nhất:", cac_cau[vi_tri])