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

tao_bang()
# print(chen_tieu_de("Thử"))
# id_ht = chen_tieu_de("Hỏi về Stack")
# print("id hội thoại:", id_ht)

# luu_tin_nhan(id_ht, "user", "Stack là gì?")
# luu_tin_nhan(id_ht, "assistant", "Stack là một cấu trúc dữ liệu hoạt động theo nguyên tắc LIFO (Last In First Out), phần tử vào sau cùng sẽ được lấy ra trước tiên, giống như chồng đĩa.")
tao_bang()

id_fake = chen_tieu_de("Test bot giả")
luu_tin_nhan(id_fake, "user", "Stack là gì?")
luu_tin_nhan(id_fake, "assistant", "Bot giả trả lời câu: Stack là gì?", "fake")
print("Hội thoại fake:", id_fake)

id_claude = chen_tieu_de("Test Claude")
luu_tin_nhan(id_claude, "user", "Stack là gì?")
luu_tin_nhan(id_claude, "assistant",
             "Stack là một cấu trúc dữ liệu hoạt động theo nguyên tắc LIFO (Last In First Out), phần tử vào sau cùng sẽ được lấy ra trước tiên, giống như chồng đĩa.",
             "au.anthropic.claude-haiku-4-5-20251001-v1:0",
             {"input_tokens": 32, "output_tokens": 99, "tien": 0.000053})
print("Hội thoại Claude:", id_claude)