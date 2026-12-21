"""san_choi_sql.py: sân chơi để thử tạo bảng, chèn, truy vấn SQLite.
 
Chạy: uv run python san_choi_sql.py
Muốn làm lại từ đầu: xóa file san_choi.db rồi chạy lại.
Xem dữ liệu: bấm vào san_choi.db trong VS Code (cần extension SQLite Viewer).
"""
import sqlite3
 
TEN_FILE = "san_choi.db"
 
 
def ket_noi_db():
    ket_noi = sqlite3.connect(TEN_FILE)
    ket_noi.execute("PRAGMA foreign_keys = ON")
    ket_noi.row_factory = sqlite3.Row
    return ket_noi
 
 
def in_bang(tieu_de, cac_dong):
    print("---", tieu_de, "---")
    if len(cac_dong) == 0:
        print("(không có dòng nào)")
    for dong in cac_dong:
        print(dict(dong))
    print()
 
 
# ===== 1. TẠO BẢNG =====
ket_noi = ket_noi_db()
ket_noi.executescript("""
CREATE TABLE IF NOT EXISTS hoi_thoai (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tieu_de TEXT NOT NULL,
    thoi_gian_tao TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS tin_nhan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hoi_thoai_id INTEGER NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
    noi_dung TEXT NOT NULL,
    thoi_gian TEXT DEFAULT CURRENT_TIMESTAMP,
    model TEXT,
    input_tokens INTEGER,
    output_tokens INTEGER,
    tien REAL,
    FOREIGN KEY (hoi_thoai_id) REFERENCES hoi_thoai(id) ON DELETE CASCADE
);
""")
print("Đã tạo bảng (nếu chưa có)\n")
 
 
# ===== 2. CHÈN DỮ LIỆU =====
con_tro = ket_noi.execute("INSERT INTO hoi_thoai (tieu_de) VALUES (?)", ("Hỏi về Stack",))
id_cuoc = con_tro.lastrowid
print("Cuộc trò chuyện mới có id =", id_cuoc, "\n")
 
ket_noi.execute(
    "INSERT INTO tin_nhan (hoi_thoai_id, role, noi_dung) VALUES (?, ?, ?)",
    (id_cuoc, "user", "Stack là gì?"),
)
ket_noi.execute(
    "INSERT INTO tin_nhan (hoi_thoai_id, role, noi_dung, model, input_tokens, output_tokens, tien) VALUES (?, ?, ?, ?, ?, ?, ?)",
    (id_cuoc, "assistant", "Stack là cấu trúc LIFO.", "haiku-4-5", 50, 106, 0.00058),
)
ket_noi.commit()
 
 
# ===== 3. TRUY VẤN =====
in_bang("Tất cả cuộc trò chuyện", ket_noi.execute("SELECT * FROM hoi_thoai").fetchall())
 
in_bang(
    "Lịch sử cuộc vừa tạo",
    ket_noi.execute("SELECT role, noi_dung FROM tin_nhan WHERE hoi_thoai_id = ? ORDER BY id", (id_cuoc,)).fetchall(),
)
 
in_bang(
    "Tổng tiền từng cuộc",
    ket_noi.execute("""
        SELECT hoi_thoai.id, hoi_thoai.tieu_de, COUNT(tin_nhan.id) AS so_tin, SUM(tin_nhan.tien) AS tong_tien
        FROM hoi_thoai
        JOIN tin_nhan ON tin_nhan.hoi_thoai_id = hoi_thoai.id
        GROUP BY hoi_thoai.id
    """).fetchall(),
)
 
tong = ket_noi.execute("SELECT SUM(tien) FROM tin_nhan").fetchone()[0]
print("Tổng tiền tất cả:", tong, "USD\n")
 
 
# ===== 4. TỰ THỬ (bỏ dấu # ở từng khối rồi chạy lại) =====
 
# Thử 1: lưu role sai -> bị CHECK chặn
# ket_noi.execute("INSERT INTO tin_nhan (hoi_thoai_id, role, noi_dung) VALUES (?, ?, ?)", (id_cuoc, "bot", "abc"))
 
# Thử 2: lưu vào cuộc không tồn tại -> bị FOREIGN KEY chặn
# ket_noi.execute("INSERT INTO tin_nhan (hoi_thoai_id, role, noi_dung) VALUES (?, ?, ?)", (999, "user", "abc"))
 
# Thử 3: đổi tiêu đề
# ket_noi.execute("UPDATE hoi_thoai SET tieu_de = ? WHERE id = ?", ("Ôn tập Stack", id_cuoc))
# ket_noi.commit()
 
# Thử 4: xóa cuộc đầu tiên -> tin nhắn của nó tự mất (CASCADE)
# ket_noi.execute("DELETE FROM hoi_thoai WHERE id = ?", (1,))
# ket_noi.commit()
# in_bang("Tin nhắn sau khi xóa cuộc 1", ket_noi.execute("SELECT * FROM tin_nhan").fetchall())
 
ket_noi.close()
 