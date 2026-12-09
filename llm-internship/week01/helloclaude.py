# week01/hello_claude.py
import os

import anthropic
from dotenv import load_dotenv

# Đọc .env. override=True để giá trị trong .env thắng biến môi trường cũ trên máy
load_dotenv(override=True)

# Client tự đọc ANTHROPIC_API_KEY và ANTHROPIC_BASE_URL từ môi trường
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]

response = client.messages.create(
    model=MODEL,
    max_tokens=2000,  # bắt buộc với Claude: số token tối đa cho câu trả lời
    system="Bạn là trợ giảng AI, trả lời bằng tiếng Việt, ngắn gọn.",
    messages=[
        {"role": "user", "content": "Giải thích LLM là gì trong 3 câu, cho sinh viên năm nhất."}
    ],
)


print(response.model_dump_json(indent=2))
print(f"Content: {response}")
for block in response.content:
    if block.type == "text":
        print(block.text)

print(f"Token vào: {response.usage.input_tokens}, token ra: {response.usage.output_tokens}")
print(f"Lý do dừng: {response.stop_reason}")
