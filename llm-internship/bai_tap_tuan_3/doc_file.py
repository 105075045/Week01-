import re
import sys
import unicodedata
 
import docx
import pymupdf4llm
import trafilatura
 
 
# Làm sạch một khối chữ: thống nhất mã tiếng Việt, nối dòng bị ngắt, bỏ dấu cách thừa
def lam_sach(text):
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u00ad", "").replace("\u00a0", " ")
    text = re.sub(r"[ \t]*\n[ \t]*", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()
 
 
# Đọc PDF bằng pymupdf4llm, mỗi trang một dict, cảnh báo trang không có chữ
def doc_pdf(duong_dan):
    ket_qua = []
    cac_trang = pymupdf4llm.to_markdown(duong_dan, page_chunks=True, header=False, footer=False)
    for trang in cac_trang:
        so_trang = trang["metadata"]["page_number"]
        text = unicodedata.normalize("NFC", trang["text"]).strip()
        if text == "":
            print("[cảnh báo] trang", so_trang, "không có chữ, có thể là ảnh scan")
            continue
        ket_qua.append({"nguon": duong_dan, "trang": so_trang, "text": text})
    return ket_qua
 
 
# Đọc Word: làm sạch từng đoạn văn và từng hàng của bảng, gom thành một text, trang để là 0
def doc_word(duong_dan):
    ""
 
 
# Đọc trang web: tải về, lấy nội dung chính, làm sạch từng đoạn, trang để là 0
def doc_web(url):
    ""
 
# Nhìn đuôi file hoặc "http" để chọn đúng hàm đọc, không hỗ trợ thì báo ValueError
def doc(nguon):
    if nguon.startswith("http"):
        return doc_web(nguon)
    if nguon.lower().endswith(".pdf"):
        return doc_pdf(nguon)
    if nguon.lower().endswith(".docx"):
        return doc_word(nguon)
    raise ValueError("Chưa hỗ trợ: " + nguon)
 
 
if __name__ == "__main__":
    for t in doc(sys.argv[1]):
        print("===== Trang", t["trang"], "-", len(t["text"]), "ký tự")
        print(t["text"][:500])
 