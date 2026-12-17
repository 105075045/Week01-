import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
import anthropic
from schema import JobPosting

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]
BASE = Path(__file__).parent

# ===== Cài đặt =====
CAU_HOI = "Tin nào trả lương bằng đô la Mỹ (USD), của công ty nào, mức bao nhiêu?"
DAP_AN = "Northbridge"   # câu trả lời đúng phải có chữ này
SO_LAN = 5               # mỗi cấu hình chạy mấy lần


# ===== Đọc dữ liệu =====
# 10 tin gốc
cac_tin = []
for path in sorted((BASE / "data").glob("jd_*.txt")):
    cac_tin.append(path.read_text(encoding="utf-8"))

# 10 kết quả trích xuất từ bài tập 2 (đã có sẵn, không tốn tiền gọi lại)
ket_qua = json.loads((BASE / "output" / "ket_qua.json").read_text(encoding="utf-8"))


# ===== 3 cách lắp context =====
def context_A():
    # A: nối liền 10 tin, không có thẻ
    return "\n\n".join(cac_tin)


def context_B():
    # B: mỗi tin bọc trong thẻ có id
    phan = []
    for i, tin in enumerate(cac_tin, start=1):
        phan.append(f'<job id="{i}">\n{tin}\n</job>')
    return "\n".join(phan)


def context_C():
    # C: chỉ đưa bảng gọn lấy từ kết quả trích xuất
    dong = ["id | công ty | địa điểm | vị trí | lương"]
    for i, item in enumerate(ket_qua, start=1):
        job = JobPosting.model_validate(item)   # Pydantic kiểm tra + cho dùng dấu chấm
        for p in job.positions:
            luong = f"{p.salary_min}-{p.salary_max} {p.currency}"
            dong.append(f"{i} | {job.company} | {job.location} | {p.title} | {luong}")
    return "\n".join(dong)


# ===== Gọi Claude và đo =====
def chay(ten, context):
    so_dung = 0
    tong_token = 0
    tong_giay = 0

    for lan in range(SO_LAN):
        prompt = f"""<du_lieu>
{context}
</du_lieu>

Dựa vào dữ liệu trên, trả lời ngắn gọn: {CAU_HOI}"""

        bat_dau = time.perf_counter()
        r = client.messages.create(
            model=MODEL,
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}],
        )
        giay = time.perf_counter() - bat_dau

        tra_loi = r.content[0].text
        if DAP_AN.lower() in tra_loi.lower():
            so_dung = so_dung + 1
        tong_token = tong_token + r.usage.input_tokens
        tong_giay = tong_giay + giay

    print(f"Cấu hình {ten}: đúng {so_dung}/{SO_LAN} | "
          f"input trung bình {tong_token // SO_LAN} token | "
          f"{tong_giay / SO_LAN:.1f} giây/lần")
    print("   Câu trả lời lần cuối:", tra_loi.replace("\n", " ")[:150])


chay("A (nối liền)", context_A())
chay("B (có thẻ)", context_B())
chay("C (bảng gọn)", context_C())