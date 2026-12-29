import os
import re
import zlib
from abc import ABC, abstractmethod

import numpy as np
from dotenv import load_dotenv

load_dotenv(override=True)


# Class cha: quy định mọi embedding phải có 2 hàm này
class Embed(ABC):

    @abstractmethod
    def tai_lieu(self, cac_cau):
        "Đổi các chữ của tài liệu sang vecto đa chiều, chuẩn hóa về 1"

    @abstractmethod
    def cau_hoi(self, cau):
        "Đổi các chữ của câu hỏi sang vecto đa chiều, chuẩn hóa về 1"


class EmbedFake(Embed):
    ten = "fake"

    def _vector(self, cau):
        v = np.zeros(512)                                  # 512 ô, ban đầu bằng 0
        for tu in re.findall(r"\w+", cau.lower()):         # tách từ
            o = zlib.crc32(tu.encode("utf-8")) % 512       # từ này rơi vào ô nào
            v[o] = v[o] + 1                                # cộng ô đó thêm 1
        do_dai = np.linalg.norm(v)
        if do_dai > 0:
            v = v / do_dai                                 # đưa độ dài về 1
        return v.tolist()

    def tai_lieu(self, cac_cau):
        cac_vector = []
        for cau in cac_cau:
            cac_vector.append(self._vector(cau))
        return cac_vector

    def cau_hoi(self, cau):
        return self._vector(cau)

class EmbedLocal(Embed):
    def __init__(self, ten, ma_model, nhan_tai_lieu="", nhan_cau_hoi="", max_token=None):
        from sentence_transformers import SentenceTransformer
        self.ma_model = SentenceTransformer(ma_model)
        self.nhan_tai_lieu = nhan_tai_lieu
        self.ten = ten
        self.nhan_cau_hoi = nhan_cau_hoi
        if max_token:
            self.model.max_seq_length = max_token

    def tai_lieu(self, cac_cau):
        cac_vector = []
        for cau in cac_cau:
            vector = self.ma_model.encode(self.nhan_tai_lieu + cau, normalize_embeddings=True,batch_size=8, show_progress_bar=True)
            cac_vector.append(vector.tolist())
        return cac_vector    
    def cau_hoi(self, cau):
        vector = self.ma_model.encode(self.nhan_cau_hoi + cau, normalize_embeddings=True,batch_size=8, show_progress_bar=True)
        return vector.tolist()


# Chọn model theo EMBED trong .env: fake, bge hoặc e5
def get_embed(ten=None):
    ten = ten or os.getenv("EMBED", "bge")
    if ten == "fake":
        return EmbedFake()
    if ten == "bge":
        return EmbedLocal("bge", "BAAI/bge-m3", max_token=1024)
    if ten == "e5":
        return EmbedLocal("e5", "intfloat/multilingual-e5-small", "passage: ", "query: ")
    raise ValueError(f"Không có embedding tên: {ten}")


# Chạy thử
if __name__ == "__main__":
    # for ten in ["fake", "e5"]:
        embed = get_embed("fake")
        vector = embed.tai_lieu(["Vắng mặt trên 20% thì bị cấm thi.", "Học phí đóng theo kỳ."])
        v = embed.cau_hoi("Nghỉ học nhiều có sao không?")
        # print(embed.ten, len(vector), len(vector[0]), len(v), round(float(np.linalg.norm(v)), 3))
        print(vector)
        print("----------------------------")
        print(v)
        print("----------------------------")
        print(len(vector), len(vector[0]))  