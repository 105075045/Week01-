import os
import re
from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]

DATA = """Điều kiện học bổng:
- GPA từ 3.2 trở lên
- Không có môn nào dưới 5.0 (thang 10)
- Tích lũy từ 15 tín chỉ trở lên trong kỳ
- Điểm rèn luyện từ 80 trở lên. Ngoại lệ: nếu GPA từ 3.6 trở lên thì rèn luyện chỉ cần từ 70.

Danh sách sinh viên:
- An:    GPA 3.4, môn thấp nhất 5.5, 16 tín chỉ, rèn luyện 78
- Bình:  GPA 3.7, môn thấp nhất 6.0, 15 tín chỉ, rèn luyện 72
- Chi:   GPA 3.5, môn thấp nhất 4.8, 18 tín chỉ, rèn luyện 90
- Dũng:  GPA 3.3, môn thấp nhất 7.0, 14 tín chỉ, rèn luyện 85"""

# ---------- Cách 1: KHÔNG CoT, bắt trả lời ngay ----------
NO_COT = DATA + """

Những sinh viên nào đạt học bổng? Chỉ trả về danh sách tên, không giải thích."""

# ---------- Cách 2: CÓ CoT, lập luận trước, đáp án sau ----------
WITH_COT = DATA + """

Những sinh viên nào đạt học bổng?
Trước tiên, trong thẻ <reasoning>, kiểm tra lần lượt từng sinh viên với từng điều kiện.
Sau đó ghi danh sách tên sinh viên đạt trong thẻ <answer>."""


def ask_claude(prompt):
    response = client.messages.create(
        model=MODEL,
        max_tokens=3000,
        messages=[{"role": "user", "content": prompt}],
    )
    for block in response.content:
        if block.type == "text":
            return block.text.strip(), response.usage.output_tokens


# Chạy cách 1
answer1, tokens1 = ask_claude(NO_COT)
print("=== KHÔNG CoT ===")
print(answer1)
print("Token output:", tokens1)

# Chạy cách 2
full_text, tokens2 = ask_claude(WITH_COT)
reasoning = re.search(r"<reasoning>(.*?)</reasoning>", full_text, re.DOTALL)
answer2 = re.search(r"<answer>(.*?)</answer>", full_text, re.DOTALL)

print("\n=== CÓ CoT ===")
print("[Lập luận]", reasoning.group(1).strip() if reasoning else "(không có)")
print("[Đáp án]", answer2.group(1).strip() if answer2 else full_text)
print("Token output:", tokens2)

import random

def make_students(n):
    names = ["SV" + str(i) for i in range(1, n + 1)]
    students = []
    for name in names:
        s = {
            "name": name,
            "gpa": round(random.uniform(3.0, 3.9), 1),
            "min_score": round(random.uniform(4.5, 8.0), 1),
            "credits": random.randint(13, 18),
            "conduct": random.randint(65, 95),
        }
        students.append(s)
    return students

def passes(s):
    """Python tự xét: đây là đáp án chuẩn để chấm model."""
    nguong_ren_luyen = 70 if s["gpa"] >= 3.6 else 80
    return (s["gpa"] >= 3.2 and s["min_score"] >= 5.0
            and s["credits"] >= 15 and s["conduct"] >= nguong_ren_luyen)

def get_names(text):
    """Lấy các tên dạng SV12 trong câu trả lời."""
    return set(re.findall(r"SV\d+", text))

random.seed(42)                      # cố định để lần nào chạy cũng ra cùng danh sách
students = make_students(30)
correct = {s["name"] for s in students if passes(s)}

lines = [f"- {s['name']}: GPA {s['gpa']}, môn thấp nhất {s['min_score']}, "
         f"{s['credits']} tín chỉ, rèn luyện {s['conduct']}" for s in students]
data = DATA.split("Danh sách sinh viên:")[0] + "Danh sách sinh viên:\n" + "\n".join(lines)

print("Đáp án chuẩn:", sorted(correct))
for lan in range(1, 4):
    text1, tok1 = ask_claude(data + "\n\nNhững sinh viên nào đạt học bổng? Chỉ trả về danh sách tên.")
    text2, tok2 = ask_claude(data + "\n\nNhững sinh viên nào đạt học bổng? Kiểm tra từng sinh viên trong <reasoning>, ghi danh sách đạt trong <answer>.")
    ans2 = re.search(r"<answer>(.*?)</answer>", text2, re.DOTALL)
    names1 = get_names(text1)
    names2 = get_names(ans2.group(1) if ans2 else text2)
    print(f"Lần {lan}: KHÔNG CoT đúng={names1 == correct} ({tok1} token) | "
          f"CÓ CoT đúng={names2 == correct} ({tok2} token)")