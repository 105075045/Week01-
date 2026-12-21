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
#   ├─ __init__           : model, lan_cuoi, tien_tong, so_lan_goi
#   ├─ stream_chat        : @abstractmethod, lớp con tự viết, yield từng mảnh chữ
#   ├─ chat               : dùng lại stream_chat, ghép thành chuỗi, return
#   └─ ghi_so_lieu        : tính tiền, ghi lan_cuoi, cộng dồn
# FakeClient(LLMClient)   : stream_chat giả (test miễn phí)
# ClaudeClient(LLMClient) : stream_chat gọi Claude thật
# get_client()            : đọc .env, trả về đúng lớp con

BANG_GIA =  { 
            "haiku-4-5":{"input_gia": 0.1,"output_gia": 0.5},
             "sonnet-4-5":{"input_gia": 2.0,"output_gia": 10.0}
            }      
# # print(BANG_GIA["haiku-4-5"]["output_gia"])
# print (BANG_GIA.items())
# print (BANG_GIA.keys())

def tra_gia(model):
    for ten in BANG_GIA:
        if ten in model:
            return BANG_GIA[ten]
    return {"input_gia": 0.0, "output_gia": 0.0}   
    # return ("Không tìm đc nhà cung cấp tương ứng")


# print (tra_gia("au.anthropic.claude-haiku-4-5-20251001-v1:0"))
    
# {"input_gia": 2.0,"output_gia": 10.0}
# print (tra_gia("au.anthropic.claude-haiku-4-5-20251001-v1:0")["input_gia"])

class LLM_CLient(ABC):
    model: str
    tien_tong: float
    thong_tin: dict

    def __init__(self, model): 
        self.model =  model
        self.tien_tong = 0.0 
        self.thong_tin = {}
    @abstractmethod
    def stream_chat(self,system, messages):
        "#Các Lớp Con phải:"
        "Viết cấu hình stream ra lấy từng mảnh text,"
        "#Dầu Ra:"
        "trả ra tin nhắn từng mảnh(yield)"
        "Số input output token mỗi lần gọi "

    def chat(self, system, messages):
        output = ""
        for manh in self.stream_chat(system, messages):
            output = output + manh
        return output
    def ghi_so_lieu(self, input_tokens, output_tokens):
        gia = tra_gia(self.model)
        tien = (gia["input_gia"] * input_tokens + gia["output_gia"] * output_tokens) / 1000000
        self.tien_tong = self.tien_tong + tien
        self.thong_tin = {"input_tokens":input_tokens,
                          "output_tokens":output_tokens,
                          "tien":tien
                          }

class Claude(LLM_CLient):
    def __init__(self, model): 
        super().__init__(model)
        self.client = anthropic.Anthropic()
        self.tien_tong = 0.0 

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
                if manh.type == "message_stop":
                    self.ghi_so_lieu(manh.message.usage.input_tokens, manh.message.usage.output_tokens)
    
class FakeClient(LLM_CLient):
    def stream_chat(self,system, messages):
        cau_hoi = messages[-1]["content"]
        tra_loi = "Bot giả trả lời câu: " + cau_hoi
        for manh in tra_loi.split(" "):
            # time.sleep(0.05)
            yield manh + " "
        self.ghi_so_lieu(0, 0)
                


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
    print("Token đầu vào:",llm.thong_tin["input_tokens"])
    print("Token đầu ra:",llm.thong_tin["output_tokens"])
    print(f"Tiền gọi mỗi lượt: {llm.thong_tin['tien']:.6f} USD")
    
    # if manh.type == "content_block_delta" and manh.delta.type == "text_delta":
    #     print(manh.model_dump_json(indent=2, exclude_none=True))
    #     # print(manh.delta.text,end="",flush = True)      
    # if manh.type == "message_stop":
    #     print(manh.message.content[0].model_dump_json(indent=2, exclude_none=True))

# if __name__ == "__main__":
#     hien_thi(get_client("fake"))
#     hien_thi(get_client("claude"))

    


                        
