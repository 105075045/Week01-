import os
from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]

# ---------- Prompt 1: ZERO-SHOT (chỉ có yêu cầu) ----------
ZERO_SHOT = """Phân loại tin tuyển dụng dưới đây vào đúng một nhãn: AI/ML, Backend, Frontend, Data, Khác.
Chỉ trả về tên nhãn.

<job>{job}</job>"""

# ---------- Prompt 2: FEW-SHOT (yêu cầu + ví dụ mẫu) ----------
FEW_SHOT = """Phân loại tin tuyển dụng dưới đây vào đúng một nhãn: AI/ML, Backend, Frontend, Data, Khác.
Chỉ trả về tên nhãn.

Ví dụ:
<job>TTS Data Engineer: xây pipeline ETL bằng Airflow, Spark</job> -> Data
<job>Thực tập AI: fine-tune model, viết API FastAPI phục vụ model</job> -> AI/ML
<job>Intern Backend: viết API Django, có dùng OpenAI API để tóm tắt ticket</job> -> Backend

<job>{job}</job>"""


def ask_claude(prompt):
    response = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    for block in response.content:
        if block.type == "text":
            return block.text.strip()


# ---------- Chạy thử: (tin tuyển dụng, đáp án đúng) ----------
tests = [
    ("Intern Python: viết chatbot chăm sóc khách hàng bằng LangChain + RAG", "AI/ML"),
    ("TTS: xây microservice Go, tích hợp Gemini API để phân loại email", "Backend"),
    ("Thực tập BI: làm dashboard Power BI từ dữ liệu bán hàng", "Data"),
]

for job, answer in tests:
    zero = ask_claude(ZERO_SHOT.format(job=job))
    few = ask_claude(FEW_SHOT.format(job=job))
    print("Đáp án:", answer, "| zero-shot:", zero, "| few-shot:", few)