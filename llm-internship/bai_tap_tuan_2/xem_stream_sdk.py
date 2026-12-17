"""Xem đối tượng "stream" của SDK (client.messages.stream) đưa ra những gì.

Chạy: uv run xem_stream_sdk.py   (tốn khoảng 100 token)

Khác với streaming.py (dùng create(stream=True) -> chỉ có sự kiện GỐC của server),
ở đây lặp qua chính đối tượng "stream" -> thấy cả sự kiện gốc LẪN sự kiện SDK tự thêm.
"""
import os

from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)

client = anthropic.Anthropic()
model = os.environ["ANTHROPIC_MODEL_ID"]

with client.messages.stream(
    model=model,
    max_tokens=40,                    # nhỏ để màn hình không quá dài
    system="Trả lời ngắn gọn bằng tiếng Việt.",
    messages=[{"role": "user", "content": "Stack là gì? Trả lời 1 câu."}],
) as stream:

    # ===== PHẦN 1: từng sự kiện mà đối tượng stream đưa ra =====
    so_thu_tu = 0
    for su_kien in stream:
        so_thu_tu = so_thu_tu + 1
        print(f"===== Sự kiện {so_thu_tu}: {su_kien.type} =====")
        print(su_kien.model_dump_json(indent=2, exclude_none=True))

    # ===== PHẦN 2: Message đầy đủ mà get_final_message() trả về =====
    final = stream.get_final_message()

print()
print("#################### get_final_message() ####################")
print(final.model_dump_json(indent=2, exclude_none=True))

# Lưu ý: một stream chỉ đọc được 1 lần.
# Ở trên đã lặp "for su_kien in stream" rồi thì KHÔNG lặp stream.text_stream được nữa
# (giống generator đã chạy hết). Muốn xem text_stream thì chạy file vd_yield.py.
