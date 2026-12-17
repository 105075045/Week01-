import os, json
from pathlib import Path
from dotenv import load_dotenv
import anthropic
from schema2 import Job_Description_Schema

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]
BASE = Path(__file__).parent

EDUCATION_ENUM = Job_Description_Schema["properties"]["education"]["enum"]


def bo_khung(text):
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    return text.strip()


def kiem_tra_data(data):
    for truong in ["company", "location", "education", "positions"]:
        if truong not in data:
            raise ValueError(f"Thiếu trường {truong}")

    if data["company"] is not None and not isinstance(data["company"], str):
        raise ValueError("company phải là chữ hoặc null")
    if data["location"] is not None and not isinstance(data["location"], str):
        raise ValueError("location phải là chữ hoặc null")
    if data["education"] not in EDUCATION_ENUM:
        raise ValueError(f"education sai: {data['education']}")

    if not isinstance(data["positions"], list) or len(data["positions"]) == 0:
        raise ValueError("positions phải là danh sách và có ít nhất 1 vị trí")

    CURRENCY_ENUM = Job_Description_Schema["properties"]["positions"]["items"]["properties"]["currency"]["enum"]

    for p in data["positions"]:
        for truong in ["title", "salary_min", "salary_max", "currency"]:
            if truong not in p:
                raise ValueError(f"Vị trí thiếu {truong}: {p}")
        if not isinstance(p["title"], str):
            raise ValueError(f"title phải là chữ: {p['title']}")
        for truong in ["salary_min", "salary_max"]:
            if p[truong] is not None and not isinstance(p[truong], int):
                raise ValueError(f"{truong} phải là số nguyên hoặc null: {p[truong]}")
        if p["currency"] not in CURRENCY_ENUM:
            raise ValueError(f"currency sai: {p['currency']}")


ket_qua = []

for path in sorted((BASE / "data").glob("jd_*.txt")):
    jd = path.read_text(encoding="utf-8")

#     prompt = f"""Trích xuất thông tin từ tin tuyển dụng sau.
# Chỉ trả về JSON theo schema này, không thêm chữ nào khác, không dùng ```:
# {json.dumps(Job_Description_Schema, ensure_ascii=False)}

# <jd>{jd}</jd>"""

    prompt = f"""
    # Quy ước 
    Bạn là một chuyển gia phân tích thông tin tuyển dụng từ các trang đăng thông tin tuyển dụng (JD)
    Ngôn ngữ sử dụng của bạn là Tiếng Việt. Nếu Bạn gặp thông tin từ ngôn ngữ khác hãy dịch sang Tiếng Việt
    # Dữ liệu bạn được cung cấp
    Bạn được cung cấp một tin tuyển dụng (JD), được đặt trong cặp thẻ xml <jd>...</jd>
    # Nhiệm vụ của bạn
    Bạn hãy phân tích nội dung tuyển dụng được cung cấp và trích xuất thông tin theo đúng schema json định nghĩa bên dưới.
    # Định dạng dữ liệu bạn sinh ra
    Chỉ trả về dữ liệu JSON theo schema này, không thêm bất kỳ chữ hoặc nội dung nào khác,phía trước hoặc sau json (không bắt đầu bằng ```,```json)
    # Schema JSON định nghĩa dữ liệu bạn cần sinh ra
    {json.dumps(Job_Description_Schema, ensure_ascii=False)}
    # Thông tin tuyển dụng (JD) bạn cần phân tích
    <jd>{jd}</jd>"""

    

    r = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )

    text = r.content[0].text
    data = json.loads(bo_khung(text))

    try:
        kiem_tra_data(data)
        print(path.name, "xong")
    except ValueError as e:
        print(path.name, "SAI HÌNH DẠNG:", e)

    ket_qua.append(data)

(BASE / "output").mkdir(exist_ok=True)
(BASE / "output" / "ket_qua.json").write_text(
    json.dumps(ket_qua, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
print(f"Đã lưu {len(ket_qua)} kết quả")