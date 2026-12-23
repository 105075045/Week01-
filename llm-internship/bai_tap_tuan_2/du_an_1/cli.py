import db
import llm_client
from pathlib import Path

THU_MUC = Path(__file__).parent
SYSTEM = (THU_MUC / "prompt.md").read_text(encoding="utf-8")


def hoi_tieu_de():
    print("=== Danh sách cuộc trò chuyện ===")
    for dong in db.hien_cac_tieu_de():
        print(dong["id"], "-", dong["tieu_de"])

    while True:
        lua_chon = input("Nhập id để mở lại, hoặc gõ 'tạo' để tạo mới: ")

        if lua_chon == "tạo":
            tieu_de = input("Tiêu đề: ")
            if tieu_de == "":
                tieu_de = "Cuộc trò chuyện mới"
            id_moi = db.chen_tieu_de(tieu_de)
            return id_moi

        try:
            id_chon = int(lua_chon)
        except ValueError:
            print("Vui lòng nhập số hoặc gõ 'tạo'")
            continue

        lich_su = db.lay_tin_nhan(id_chon)
        if len(lich_su) == 0:
            print("Không có cuộc trò chuyện nào với id", id_chon)
            continue

        print("--- Lịch sử ---")
        for tin in lich_su:
            print(tin["role"], ":", tin["content"])
        return id_chon
         
    

def main():
    db.tao_bang()
    llm = llm_client.get_client("claude")
    id = hoi_tieu_de()

    while True:
        cau_hoi = input("Bạn: ")
        if cau_hoi == ("/thoat"):
            break 
        db.luu_tin_nhan(id, "user", cau_hoi)
        lich_su = db.lay_tin_nhan(id)
        print("Bot trả lời:")
        for manh in llm.stream_chat(SYSTEM, lich_su):
            print(manh, end="", flush=True)
        print()
        tin_nhan_cuoi = llm.chat(SYSTEM, lich_su)
        db.luu_tin_nhan(id, "assistant", tin_nhan_cuoi, llm.model,llm.thong_tin)
        tien_tong = db.lay_tien_tong()
        print("Tiền tổng:", tien_tong)
if __name__ == "__main__":
    main() 