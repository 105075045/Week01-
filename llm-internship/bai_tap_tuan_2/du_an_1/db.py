import sqlite3
 
TEN_FILE = "du_lieu.db"

def ket_noi_db():
    ket_noi = sqlite3.connect(TEN_FILE)
    ket_noi.execute("PRAGMA foreign_keys = ON")
    ket_noi.row_factory = sqlite3.Row
    return ket_noi

def tao_bang():
    ket_noi = ket_noi_db()
    ket_noi.executescript("""
CREATE TABLE IF NOT EXISTS hoi_thoai (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tieu_de TEXT NOT NULL,
    thoi_gian_tao TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS tin_nhan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_hoi_thoai INTEGER NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
    noi_dung TEXT NOT NULL,
    thoi_gian TEXT DEFAULT CURRENT_TIMESTAMP,
    model TEXT,
    input_tokens INTEGER,
    output_tokens INTEGER,
    tien REAL,
    FOREIGN KEY (id_hoi_thoai) REFERENCES hoi_thoai(id) ON DELETE CASCADE
);
""")
    ket_noi.close()

# tao_bang()

def chen_tieu_de(tieu_de):
     ket_noi = ket_noi_db()
     tim_id = ket_noi.execute(
     "INSERT INTO hoi_thoai(tieu_de) VALUES (?)",
        (tieu_de,),
     )
     id_moi = tim_id.lastrowid
     ket_noi.commit()
     ket_noi.close()
     return id_moi 
def hien_cac_tieu_de():
    ket_noi = ket_noi_db()
    cac_tieu_de = ket_noi.execute(
        "SELECT id, tieu_de FROM hoi_thoai ORDER BY id DESC"
    )

    tieu_de = cac_tieu_de.fetchall()
    ket_noi.close()
    return tieu_de
def luu_tin_nhan(id, role, noi_dung, model=None, thong_tin=None):
    input_tokens = None
    output_tokens = None
    tien = None
    if thong_tin is not None:
        input_tokens = thong_tin["input_tokens"]
        output_tokens = thong_tin["output_tokens"]
        tien = thong_tin["tien"]
    ket_noi = ket_noi_db()
    ket_noi.execute(
        "INSERT INTO tin_nhan(id_hoi_thoai, role, noi_dung, model, input_tokens, output_tokens, tien) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (id,role, noi_dung, model, input_tokens, output_tokens, tien),
    ) 
    ket_noi.commit()
    ket_noi.close()

def lay_tin_nhan(id_hoi_thoai):
    ket_noi = ket_noi_db()
    chay = ket_noi.execute(
        "SELECT role, noi_dung FROM tin_nhan WHERE id_hoi_thoai = (?) ORDER BY id",
        (id_hoi_thoai,),   
    )
    tin_nhan = chay.fetchall()
    ket_noi.close()
    lich_su = []
    for du_lieu in tin_nhan:
        tin = {
            "role": du_lieu["role"],
            "content": du_lieu["noi_dung"]
        }
        lich_su.append(tin)
    return lich_su

def lay_tien(id_hoi_thoai):
    ket_noi = ket_noi_db()
    chay = ket_noi.execute(
        "SELECT SUM(tien) FROM tin_nhan  WHERE id_hoi_thoai = (?)",
        (id_hoi_thoai,),
    )
    tien_tong_doan_chat = chay.fetchone()[0]
    ket_noi.close()
    return  tien_tong_doan_chat
def lay_tien_tong():
    ket_noi = ket_noi_db()
    chay = ket_noi.execute(
        "SELECT SUM(tien) FROM tin_nhan "
        
    )
    tien_tong_ca = chay.fetchone()[0]
    ket_noi.close()
    return  tien_tong_ca


# # print(chen_tieu_de("Thử"))
# # id_ht = chen_tieu_de("Hỏi về Stack")
# # print("id hội thoại:", id_ht)

# # luu_tin_nhan(id_ht, "user", "Stack là gì?")
# # luu_tin_nhan(id_ht, "assistant", "Stack là một cấu trúc dữ liệu hoạt động theo nguyên tắc LIFO (Last In First Out), phần tử vào sau cùng sẽ được lấy ra trước tiên, giống như chồng đĩa.")

# # id_fake = chen_tieu_de("Test bot giả")
# # luu_tin_nhan(id_fake, "user", "Stack là gì?")
# # luu_tin_nhan(id_fake, "assistant", "Bot giả trả lời câu: Stack là gì?", "fake")
# # print("Hội thoại fake:", id_fake)

# # id_claude = chen_tieu_de("Test Claude")
# # luu_tin_nhan(id_claude, "user", "Stack là gì?")
# # luu_tin_nhan(id_claude, "assistant",
# #              "Stack là một cấu trúc dữ liệu hoạt động theo nguyên tắc LIFO (Last In First Out), phần tử vào sau cùng sẽ được lấy ra trước tiên, giống như chồng đĩa.",
# #              "au.anthropic.claude-haiku-4-5-20251001-v1:0",
# #              {"input_tokens": 32, "output_tokens": 99, "tien": 0.000053})
# # print("Hội thoại Claude:", id_claude)

# lay_tin_nhan(7)
# lay_tien(7)


# print(lay_tin_nhan(7))
# print(lay_tien(7))

if __name__ == "__main__":
    "code test db"
    import os
    TEN_FILE = "test.db"            
    if os.path.exists(TEN_FILE):
        os.remove(TEN_FILE)  
    tao_bang()

    # Cuộc 1: Claude Haiku, chat 2 lượt
    id1 = chen_tieu_de("Hỏi về Stack")
    luu_tin_nhan(id1, "user", "Stack là gì?")
    luu_tin_nhan(id1, "assistant", "Stack là cấu trúc dữ liệu LIFO, vào sau ra trước.",
                 "haiku-4-5", {"input_tokens": 40, "output_tokens": 80, "tien": 0.00044})
    luu_tin_nhan(id1, "user", "Cho ví dụ trong đời thực?")
    luu_tin_nhan(id1, "assistant", "Ví dụ chồng đĩa: đĩa đặt lên sau cùng được lấy ra trước.",
                 "haiku-4-5", {"input_tokens": 150, "output_tokens": 120, "tien": 0.00075})

    # Cuộc 2: Claude Sonnet, 1 lượt
    id2 = chen_tieu_de("Hỏi về Queue")
    luu_tin_nhan(id2, "user", "Queue khác Stack thế nào?")
    luu_tin_nhan(id2, "assistant", "Queue là FIFO: vào trước ra trước, như xếp hàng.",
                 "sonnet-4-5", {"input_tokens": 60, "output_tokens": 200, "tien": 0.00318})

    # Cuộc 3: bot giả, 0 đồng
    id3 = chen_tieu_de("Test bot giả")
    luu_tin_nhan(id3, "user", "Xin chào")
    luu_tin_nhan(id3, "assistant", "Bot giả trả lời câu: Xin chào",
                 "fake", {"input_tokens": 0, "output_tokens": 0, "tien": 0.0})

    print("== Lịch sử các cuộc ==")
    for tin in lay_tin_nhan(id1):
        print(tin)
    for tin in lay_tin_nhan(id2):
        print(tin)        
    for tin in lay_tin_nhan(id3):
        print(tin)     
    print("Tiền cuộc 1:", f"{lay_tien(id1):.6f}", "USD")
    print("Tiền cuộc 2:", f"{lay_tien(id2):.6f}", "USD")
    print("Tiền cuộc 3:", f"{lay_tien(id3):.6f}", "USD")
    print("Tổng từ trước tới nay:", f"{lay_tien_tong():.6f}", "USD")
    print()
    print("=== Danh sách cuộc trò chuyện ===")
    for dong in hien_cac_tieu_de():
        print(dong["id"], "-", dong["tieu_de"])

    while True:
        lua_chon = input("Nhập id để xem (Enter để thoát): ")
        if lua_chon == "":
            break

        id_chon = int(lua_chon)
        lich_su = lay_tin_nhan(id_chon)

        if len(lich_su) == 0:
            print("Không có cuộc trò chuyện nào với id", id_chon)
            continue

        print("--- Lịch sử cuộc", id_chon, "---")
        for tin in lich_su:
            print(tin["role"], ":", tin["content"])

        tien = lay_tien(id_chon)
        if tien is None:
            tien = 0
        print("Tiền cuộc này:", f"{tien:.6f}", "USD")
        print()




















        