import os
import json
from pathlib import Path
from dotenv import load_dotenv
import anthropic
from pydantic import BaseModel, Field
from schema import JobPosting

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]
BASE = Path(__file__).parent

# ===== Cài đặt =====
JD_FILE = "jd_05.txt"

PROFILE = """Sinh viên năm 3 CNTT. Python khá, SQL cơ bản, Git.
Đã làm: chatbot gọi Claude API, trích xuất tin tuyển dụng thành JSON.
Đang học: RAG, AI Agent. Có thể làm full-time tại TP. Hồ Chí Minh."""


# ===== Schema cho bước 2 (thay cho FIT_SCHEMA viết tay) =====
class FitReport(BaseModel):
    score: int = Field(ge=0, le=10, description="Mức phù hợp từ 0 đến 10")
    matched: list[str] = Field(description="Kỹ năng ứng viên có và tin yêu cầu")
    missing: list[str] = Field(description="Kỹ năng tin yêu cầu mà ứng viên chưa có")
    reasoning: str = Field(description="2-3 câu giải thích điểm số")


# ===== Hàm phụ =====
def bo_khung(text):
    # Bỏ khung ```json ... ``` nếu Claude lỡ thêm vào
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]
    return text.strip()


def goi_claude(prompt):
    r = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    return r.content[0].text


def lay_schema(model_class):
    # Pydantic dịch class thành JSON Schema, rồi đổi sang chữ để nhét vào prompt
    return json.dumps(model_class.model_json_schema(), ensure_ascii=False)


# ===== Bước 1: Trích xuất thông tin =====
def buoc_1_trich_xuat(jd):
    prompt = f"""Trích xuất thông tin từ tin tuyển dụng sau.
Chỉ trả về JSON theo schema này, không thêm chữ nào khác, không dùng ```:
{lay_schema(JobPosting)}

<jd>{jd}</jd>"""

    text = goi_claude(prompt)
    # Pydantic vừa đọc JSON vừa kiểm tra hình dạng, sai là báo lỗi ngay
    job = JobPosting.model_validate_json(bo_khung(text))
    return job


# ===== Bước 2: Đánh giá mức phù hợp =====
def buoc_2_danh_gia(jd, profile):
    prompt = f"""Đánh giá mức phù hợp của ứng viên với tin tuyển dụng.
Kỹ năng "đang học" tính nửa điểm.
Chỉ trả về JSON theo schema này, không thêm chữ nào khác, không dùng ```:
{lay_schema(FitReport)}

<jd>{jd}</jd>

<profile>{profile}</profile>"""

    text = goi_claude(prompt)
    # Không cần tự kiểm tra score nữa: Field(ge=0, le=10) đã lo
    fit = FitReport.model_validate_json(bo_khung(text))
    return fit


# ===== Bước 3: Viết thư ứng tuyển =====
def buoc_3_viet_thu(job, fit, profile):
    ten_vi_tri = job.positions[0].title
    ten_cong_ty = job.company
    if ten_cong_ty is None:
        ten_cong_ty = "Quý công ty"

    prompt = f"""Bạn viết thư ứng tuyển ngắn gọn, chân thật cho sinh viên Việt Nam.
Không phóng đại kỹ năng.

<vi_tri>{ten_vi_tri} tại {ten_cong_ty}</vi_tri>
<profile>{profile}</profile>
<ky_nang_khop>{fit.matched}</ky_nang_khop>
<ky_nang_thieu>{fit.missing}</ky_nang_thieu>

Viết thư ứng tuyển 120-180 chữ: nhấn vào kỹ năng khớp,
nhắc ngắn kế hoạch bù kỹ năng thiếu."""

    return goi_claude(prompt)


# ===== Chạy chuỗi 3 bước =====
jd = (BASE / "data" / JD_FILE).read_text(encoding="utf-8")

job = buoc_1_trich_xuat(jd)
print("[1] Trích xuất:", job.company, "|", job.positions[0].title)

fit = buoc_2_danh_gia(jd, PROFILE)
print("[2] Điểm:", fit.score, "/ 10")
print("    Khớp:", fit.matched)
print("    Thiếu:", fit.missing)

if fit.score < 5:
    print("[x] Không đủ phù hợp, dừng lại.")
    print("    Lý do:", fit.reasoning)
else:
    thu = buoc_3_viet_thu(job, fit, PROFILE)
    print("[3] Thư ứng tuyển:")
    print(thu)