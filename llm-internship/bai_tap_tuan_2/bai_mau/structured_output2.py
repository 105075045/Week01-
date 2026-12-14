import os, json
from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]

# 1. Khuôn mong muốn: tự viết schema bằng dict (thay cho class EmailResult)
GROUPS = ["hoc_phi", "dao_tao", "ky_tuc_xa", "hoc_bong", "khac"]

EMAIL_SCHEMA = {
    "type": "object",
    "properties": {
        "group": {"type": "string", "enum": GROUPS},
        "urgent": {"type": "boolean", "description": "True nếu có hạn chót trong 3 ngày hoặc người gửi nói gấp"},
        "summary": {"type": "string", "description": "Tóm tắt 1 câu, dưới 20 chữ"},
    },
    "required": ["group", "urgent", "summary"],
}

EMAIL = "GẤP: phòng 302 nhà B3 bị vỡ ống nước từ sáng, nước tràn ra hành lang!"

# 2. Gửi schema bằng prompt (đổi EmailResult.model_json_schema() thành json.dumps(EMAIL_SCHEMA))
prompt = f"""Phân loại email sau.
Chỉ trả về JSON theo schema này, không thêm chữ nào khác, không dùng ```:
{json.dumps(EMAIL_SCHEMA, ensure_ascii=False)}

<email>{EMAIL}</email>"""

r = client.messages.create(
    model=MODEL,
    max_tokens=500,
    messages=[{"role": "user", "content": prompt}],
)

# 3. Lấy chữ Claude trả về (giữ nguyên)
text = r.content[0].text
print("Chữ thô:", text)

# 4. Tự kiểm tra bằng tay (thay cho EmailResult.model_validate_json)
data = json.loads(text)   # chữ → dict

if "group" not in data or "urgent" not in data or "summary" not in data:
    raise ValueError("Thiếu trường")
if data["group"] not in GROUPS:
    raise ValueError(f"group sai: {data['group']}")
if not isinstance(data["urgent"], bool):
    raise ValueError(f"urgent phải là true/false, nhận được: {data['urgent']}")
if not isinstance(data["summary"], str):
    raise ValueError("summary phải là chữ")

print("Dict:", data)
print("Nhóm:", data["group"])   # dict thì dùng ["group"], không phải .group