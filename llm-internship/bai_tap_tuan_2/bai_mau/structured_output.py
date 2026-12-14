import os, json
from typing import Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
import anthropic

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]

# 1. Khuôn mong muốn
class EmailResult(BaseModel):
    group: Literal["hoc_phi", "dao_tao", "ky_tuc_xa", "hoc_bong", "khac"]
    urgent: bool = Field(description="True nếu có hạn chót trong 3 ngày hoặc người gửi nói gấp")
    summary: str = Field(description="Tóm tắt 1 câu, dưới 20 chữ")

EMAIL = "GẤP: phòng 302 nhà B3 bị vỡ ống nước từ sáng, nước tràn ra hành lang!"

# 2. Gửi schema bằng prompt
prompt = f"""Phân loại email sau.
Chỉ trả về JSON theo schema này, không thêm chữ nào khác, không dùng ```:
{EmailResult.model_json_schema()}

<email>{EMAIL}</email>"""

r = client.messages.create(
    model=MODEL,
    max_tokens=500,
    messages=[{"role": "user", "content": prompt}],
)

# 3. Lấy chữ Claude trả về
text = r.content[0].text
print("Chữ thô:", text)

# 4. Pydantic kiểm tra chữ đó có đúng khuôn không
result = EmailResult.model_validate_json(text)
print("Object:", result)
print("Nhóm:", result.group)