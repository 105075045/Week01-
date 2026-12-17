import os
import time
import json

from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)

client = anthropic.Anthropic()
model = os.environ["ANTHROPIC_MODEL_ID"]

system_prompt = "Bạn là trợ giảng lập trình. Trả lời ngắn gọn bằng tiếng Việt."


# ===== HÀM CÓ YIELD (generator): chỉ lấy mảnh và ĐƯA RA, không tự in =====
def hoi_stream(cau_hoi: str):
    messages = [{"role": "user", "content": cau_hoi}]
    # bat_dau = time.perf_counter()

    with client.messages.stream(
        model=model,
        max_tokens=300,
        system=system_prompt,
        messages=messages,
    ) as stream:
        for manh in stream:
            yield manh

        # final = stream.get_final_message()
  

    # # chạy tới đây khi bên ngoài đã lấy hết mảnh
    # giay = time.perf_counter() - bat_dau
    # # print()
    # yield (final.usage.cache_creation_input_tokens)
    # yield(f"[số liệu] vào {final.usage.input_tokens} | ra {final.usage.output_tokens} | {giay:.2f}s | {final.stop_reason}")


# ===== CÁCH DÙNG 1: in chữ hiện dần (giống chat box) =====
# print("===== Cách 1: in từng mảnh =====")
# for manh in hoi_stream("Xin chào?"):
#      print()  
#     # print(manh, end="", flush=True)


print("------Test Stream---")
# i = 0
for manh in hoi_stream("Xin Chào"):
    # if i < 10:
    if manh.type == "content_block_delta" and manh.delta.type == "text_delta":
        print(manh.model_dump_json(indent=2, exclude_none=True))
        # print(manh.delta.text,end="",flush = True)
    if manh.type == "message_stop":
        print(manh.message.content[0].model_dump_json(indent=2, exclude_none=True))  

    #     i += 1
            
    # else:
    #     break    

# ===== CÁCH DÙNG 2: gom thành 1 chuỗi (giống hàm chat, để lưu DB) =====
# print()
# print("===== Cách 2: gom thành chuỗi =====")
# chuoi = ""
# for manh in hoi_stream("Python là gì? Trả lời 1 câu."):
#     chuoi = chuoi + manh
# print("Chuỗi đã gom:", chuoi)
# print("Độ dài:", len(chuoi), "ký tự")