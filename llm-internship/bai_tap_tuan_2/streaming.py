import os
import time

from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)

client = anthropic.Anthropic()
model = os.environ["ANTHROPIC_MODEL_ID"]

system_prompt = "Bạn là trợ giảng lập trình. Trả lời ngắn gọn bằng tiếng Việt."
messages = [
    {"role": "user", "content": "Stack và queue khác nhau thế nào?"}
]

bat_dau = time.perf_counter()
so_manh = 0

# 1. Gửi 1 request, mở kết nối stream
with client.messages.stream(
    model=model,
    max_tokens=300,
    system=system_prompt,
    messages=messages,
) as stream:

    # 2. Nhận từng mảnh chữ ngay khi Claude sinh ra
    for manh in stream.text_stream:
        so_manh = so_manh + 1
        print(manh, end="", flush=True)

    # 3. Hết mảnh: lấy bản đầy đủ (chữ + số liệu)
    final = stream.get_final_message()

# 4. In số liệu sau khi đóng kết nối
giay = time.perf_counter() - bat_dau
print()
print("-----")
print("Số mảnh nhận được:", so_manh)
print("Token vào:", final.usage.input_tokens)
print("Token ra:", final.usage.output_tokens)
print("Lý do dừng:", final.stop_reason)
print(f"Thời gian: {giay:.2f} giây")