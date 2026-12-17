class MayDem_Sai:
    def __init__(self, ten: str) -> None:
        self.ten = ten

    def bam(self) -> None:
        so_lan = 0                 # biến TẠM trong hàm: mỗi lần gọi lại bắt đầu từ 0
        so_lan = so_lan + 1
        print(self.ten, "đã bấm", so_lan, "lần")


class MayDem_Dung:
    def __init__(self, ten: str) -> None:
        self.ten = ten
        self.so_lan = 0            # THUỘC TÍNH: tạo 1 lần, nhớ qua các lần gọi

    def bam(self) -> None:
        self.so_lan = self.so_lan + 1
        print(self.ten, "đã bấm", self.so_lan, "lần")


a = MayDem_Sai("A")
a.bam()
a.bam()
a.bam()

b = MayDem_Dung("B")
b.bam()
b.bam()
b.bam()

import os
import time
from abc import ABC, abstractmethod

from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)


# ===== LỚP CHA: chỉ quy định "phải có hàm stream_chat" =====
class LLMClient(ABC):
    def __init__(self, model):
        self.model = model

    @abstractmethod
    def stream_chat(self, system, messages):
        """Lớp con phải viết: yield từng mảnh chữ."""
        ...

    def chat(self, system, messages):
        ket_qua = ""
        for manh in self.stream_chat(system, messages):
            ket_qua = ket_qua + manh
        return ket_qua


# ===== LỚP CON 1: bot giả (không tốn tiền) =====
class FakeClient(LLMClient):
    def stream_chat(self, system, messages):
        cau_hoi = messages[-1]["content"]
        tra_loi = "Bot giả trả lời câu: " + cau_hoi
        for tu in tra_loi.split(" "):
            time.sleep(0.05)
            yield tu + " "


# ===== LỚP CON 2: Claude thật =====
class ClaudeClient(LLMClient):
    def __init__(self, model):
        super().__init__(model)
        self.client = anthropic.Anthropic()

    def stream_chat(self, system, messages):
        with self.client.messages.stream(
            model=self.model,
            max_tokens=1000,
            system=system,
            messages=messages,
        ) as stream:
            for manh in stream.text_stream:
                yield manh


# ===== CHỌN LỚP CON THEO .env =====
def get_client():
    if os.getenv("LLM_PROVIDER", "claude") == "fake":
        return FakeClient("fake")
    return ClaudeClient(os.environ["ANTHROPIC_MODEL_ID"])


if __name__ == "__main__":
    llm = get_client()
    cau_hoi = [{"role": "user", "content": "Stack là gì?"}]

    print("--- stream_chat: chữ hiện dần ---")
    for manh in llm.stream_chat("Trả lời ngắn gọn.", cau_hoi):
        print(manh, end="", flush=True)
    print()

    print("--- chat: nhận cả chuỗi ---")
    print(llm.chat("Trả lời ngắn gọn.", cau_hoi))