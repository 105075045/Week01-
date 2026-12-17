import os
from pathlib import Path
from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)
client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL_ID"]
BASE = Path(__file__).parent

# Tài liệu dài: dán 15-30 trang giáo trình (dạng chữ) vào file này
DOC = (BASE / "giao_trinh.txt").read_text(encoding="utf-8")


def hoi(cau_hoi):
    r = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=[
            # Phần 1: chỉ dẫn ngắn
            {"type": "text", "text": "Bạn trả lời câu hỏi dựa trên giáo trình dưới đây."},
            # Phần 2: tài liệu dài, đánh dấu "hãy lưu cache đến hết chỗ này"
            {
                "type": "text",
                "text": f"<giao_trinh>\n{DOC}\n</giao_trinh>",
                "cache_control": {"type": "ephemeral"},
            },
        ],
        messages=[{"role": "user", "content": cau_hoi}],
    )

    u = r.usage
    # Gateway có thể không trả 2 số cache, khi đó coi như 0
    ghi_cache = u.cache_creation_input_tokens or 0
    doc_cache = u.cache_read_input_tokens or 0
    print("Câu hỏi:", cau_hoi)
    print("   input thường:", u.input_tokens)
    print("   ghi cache   :", ghi_cache)
    print("   đọc cache   :", doc_cache)


hoi("Chương 1 nói về gì?")   # lần 1: ghi cache
hoi("Chương 2 nói về gì?")   # lần 2: đọc cache