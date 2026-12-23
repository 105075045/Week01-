import streamlit as st

st.title("Trang thử")
st.write("Xin chào")
st.markdown("**chữ đậm**, *nghiêng*")
ten = st.text_input("Tên bạn")
if st.button("Chào"):
    st.write("Chào", ten)
dem = 0
if st.button("Tăng"):
    dem = dem + 1
st.write("Đếm:", dem)    
if "dem" not in st.session_state:
    st.session_state["dem"] = 0
if st.button("Tăng 2"):
    st.session_state["dem"] = st.session_state["dem"] + 1
st.write("Đếm 2:", st.session_state["dem"])
with st.chat_message("user"):
    st.write("Câu hỏi mẫu")
with st.chat_message("assistant"):
    st.write("Câu trả lời mẫu")
cau = st.chat_input("Gõ gì đó")
if cau:
    st.write("Bạn vừa gõ:", cau)