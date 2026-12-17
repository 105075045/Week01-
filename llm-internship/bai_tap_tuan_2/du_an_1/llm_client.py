"""llm_client.py: mọi lời gọi LLM trong dự án đều đi qua file này."""
import os
import time
from abc import ABC, abstractmethod
from collections.abc import Iterator
from typing import override

from dotenv import load_dotenv
import anthropic
from google import genai
from google.genai import types

load_dotenv(override=True)

# Ý tưởng tổng thế
# BANG_GIA (dict)         : tên model -> giá
# tra_gia(model)          : tìm giá theo chuỗi model
# LLMClient (ABC)         : lớp cha, hợp đồng chung
#   ├─ __init__           : model, lan_cuoi, tong_tien, so_lan_goi
#   ├─ stream_chat        : @abstractmethod, lớp con tự viết, yield từng mảnh chữ
#   ├─ chat               : dùng lại stream_chat, ghép thành chuỗi, return
#   └─ ghi_so_lieu        : tính tiền, ghi lan_cuoi, cộng dồn
# FakeClient(LLMClient)   : stream_chat giả (test miễn phí)
# ClaudeClient(LLMClient) : stream_chat gọi Claude thật
# get_client()            : đọc .env, trả về đúng lớp con

# BANG_GIA =  { 
#             "haiku-4-5":{"input_gia": 0.1,"output_gia": 0.5},
#              "sonnet-4-5":{"input_gia": 2.0,"output_gia": 10.0}
#             }      
# print(BANG_GIA["haiku-4-5"]["output_gia"])

# def tra_gia(model):
    

class LLM_CLient(ABC):
    model: str

    def __init__(self, model): 
        self.model =  model
    @abstractmethod
    def stream_chat(self,system, messages):
        ""

    def chat(self, system, messages):
        output = ""
        for manh in self.stream_chat(system, messages):
            output = output + manh
        return output
        
class Claude(LLM_CLient):
    def __init__(self, model): 
        super().__init__(model)
        self.client = anthropic.Anthropic()
   
    def stream_chat(self,system, messages):
        with self.client.messages.stream(
            model=self.model,
            max_tokens=300,
            system=system,
            messages=messages,
         ) as stream:
            for manh in stream:
                if  manh.type == "content_block_delta" and manh.delta.type == "text_delta":
                    yield manh.delta.text
class FakeClient(LLM_CLient):
    def stream_chat(self,system, messages):
        cau_hoi = messages[-1]["content"]
        tra_loi = "Bot giả trả lời câu: " + cau_hoi
        for manh in tra_loi.split(" "):
            # time.sleep(0.05)
            yield manh + " "


def get_client(nha_cung_cap="claude"):
    if nha_cung_cap == "fake":
        return FakeClient("fake")
    if nha_cung_cap == "claude":
        return Claude(os.environ["ANTHROPIC_MODEL_ID"])
    raise ValueError("Không biết nhà cung cấp: " + nha_cung_cap)

cau_hoi = [{"role": "user", "content": "Stack là gì?"}]
prompt = "Hãy trả lời ngắn gọn trong 1 câu"
def hien_thi(llm):
    for manh in llm.stream_chat(prompt, cau_hoi):
        print(manh, end="", flush=True)
    print()
    print("Đoạn Chat chat():", llm.chat(prompt, cau_hoi))
    # if manh.type == "content_block_delta" and manh.delta.type == "text_delta":
    #     print(manh.model_dump_json(indent=2, exclude_none=True))
    #     # print(manh.delta.text,end="",flush = True)
    # if manh.type == "message_stop":
    #     print(manh.message.content[0].model_dump_json(indent=2, exclude_none=True))

hien_thi(get_client("fake"))
hien_thi(get_client("claude"))

    


                        
