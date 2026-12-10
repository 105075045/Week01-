# week01/hello_claude.py
import os

import anthropic
from dotenv import load_dotenv


load_dotenv(override=True)


client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]



response = client.messages.create(
    model=MODEL,
    max_tokens=2000,  
    system="Bạn là trợ giảng AI, trả lời bằng tiếng Việt, ngắn gọn.",
    messages=[
        {"role": "user", "content": "Giải thích LLM là gì trong 3 câu, cho sinh viên năm nhất."}
    ],
    # extra_body={"temperature": 0.7,},     # mô hình này chỉ cho dùng 1 trong 2   
    extra_body={"top_p": 0.2, "top_k": 5,},  # mô hình này chỉ cho dùng 1 trong 2
#     reasoning={"effort": "medium", "depth": "medium", "breadth": "medium", "clarity": "high", "accuracy": "high", "creativity": "medium", "conciseness": "high", "relevance": "high", "coherence": "high", "engagement": "medium",}
)

# print(response.model_dump_json(indent=2))
# print(f"Content: {response}")
for block in response.content:
    if block.type == "text":
        print(block.text)

print(f"Token vào: {response.usage.input_tokens}, token ra: {response.usage.output_tokens}")
print(f"Lý do dừng: {response.stop_reason}")
