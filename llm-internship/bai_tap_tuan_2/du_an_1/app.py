import db
import llm_client
from pathlib import Path
import streamlit as st

THU_MUC = Path(__file__).parent
SYSTEM = (THU_MUC / "prompt.md").read_text(encoding="utf-8")

st.title("Gia Sư Toán")
db.tao_bang()
llm = llm_client.get_client("claude")
if "id_hoi_thoai" not in st.session_state:
    st.session_state["id_hoi_thoai"] = None

with st.sidebar:
    st.write("Tổng tiền đã sử dụng:",(db.lay_tien_tong()),"USD")
    st.write("Lịch Sử Đoạn Chat")
    with st.popover("Đoạn chat mới"):
        tieu_de = st.text_input("Tiêu đề mới")
        if st.button("Tạo"):
            if tieu_de == "":
                tieu_de = "Cuộc trò chuyện mới"
            id_moi = db.chen_tieu_de(tieu_de)
            st.session_state["id_hoi_thoai"] = id_moi
    for dong in db.hien_cac_tieu_de():
        if st.button(f"{dong['id']} - {dong['tieu_de']}", key=dong["id"]):
            st.session_state["id_hoi_thoai"] = dong["id"]

# st.write(db.lay_tin_nhan(st.session_state["id_hoi_thoai"]))            
# st.write("Đang mở cuộc:", st.session_state["id_hoi_thoai"])
if st.session_state["id_hoi_thoai"] is None:
    st.info("Chọn hoặc tạo một đoạn chat ở bên trái")
    st.stop()
id_ht = st.session_state["id_hoi_thoai"]
lich_su = db.lay_tin_nhan(id_ht)
for thong_tin in lich_su:
    with st.chat_message(thong_tin["role"]):
        st.markdown(thong_tin["content"]) 

cau_hoi = st.chat_input("Hãy nhập câu hỏi...")
if cau_hoi:
    db.luu_tin_nhan(id_ht, "user", cau_hoi)
    with st.chat_message("user"):
        st.markdown(cau_hoi)
    lich_su = db.lay_tin_nhan(id_ht)
    with st.chat_message("assistant"):
        tra_loi = st.write_stream(llm.stream_chat(SYSTEM, lich_su))
    db.luu_tin_nhan(id_ht, "assistant", tra_loi, llm.model, llm.thong_tin)
    st.caption(f"Lượt này: {llm.thong_tin['tien']:.6f} USD")   
tong = db.lay_tien(id_ht)
if tong is None:
    tong = 0
st.caption(f"Tổng đoạn chat này: {tong:.6f} USD")