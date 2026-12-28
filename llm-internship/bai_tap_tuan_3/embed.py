import os
import re
import zlib

import numpy as np
from dotenv import load_dotenv

load_dotenv(override=True)

class EmbedLocal:
    """Model mã nguồn mở chạy trên máy bằng sentence-transformers."""

    def __init__(self, ten, ma_model, tien_to_tai_lieu="", tien_to_cau_hoi="", max_token=None):
        from sentence_transformers import SentenceTransformer   # import ở đây vì nạp rất chậm
        self.ten = ten
        self.tien_to_tai_lieu = tien_to_tai_lieu
        self.tien_to_cau_hoi = tien_to_cau_hoi
        self.model = SentenceTransformer(ma_model)
        if max_token:
            self.model.max_seq_length = max_token

    def tai_lieu(self, cac_doan):
        cac_doan = [self.tien_to_tai_lieu + d for d in cac_doan]
        v = self.model.encode(cac_doan, normalize_embeddings=True, batch_size=8, show_progress_bar=True)
        return v.tolist()

    def cau_hoi(self, cau):
        return self.model.encode(self.tien_to_cau_hoi + cau, normalize_embeddings=True).tolist()


def get_embed(ten=None):
    ten = ten or os.getenv("EMBED", "bge")
    if ten == "fake":
        return EmbedFake()
    if ten == "bge":
        return EmbedLocal("bge", "BAAI/bge-m3", max_token=1024)
    if ten == "e5":
        return EmbedLocal("e5", "intfloat/multilingual-e5-small", "passage: ", "query: ")
    raise ValueError(f"Không có embedding tên: {ten}")

class EmbedFake:
    """Embedding giả: đếm từ, không tải model. Chỉ để thử code."""
    ten = "fake"

    def _vector(self, text):
        v = np.zeros(512)
        for tu in re.findall(r"\w+", text.lower()):
            v[zlib.crc32(tu.encode("utf-8")) % 512] += 1
        do_dai = np.linalg.norm(v)
        if do_dai > 0:
            v = v / do_dai
        return v.tolist()

    def tai_lieu(self, cac_doan):
        return [self._vector(d) for d in cac_doan]

    def cau_hoi(self, cau):
        return self._vector(cau)

if __name__ == "__main__":
    embed = get_embed()
    v = embed.cau_hoi("Nghỉ học nhiều có được thi không?")
    print(embed.ten, len(v))