# Week02-

Ngày 3:

Kiến thức đã học


cơ chế reasoning
effort càng cao thì model có khả năng nháp dài hơn và lâu hơn từ đó có suy nghĩ sâu hơn
đổi lại sẽ bị chậm và tốn token hơn, sự khác biệt sẽ thấy rõ ở các bài toán phức tạp


model claude khi dùng reason sẽ không dùng dc top k


streaming ( sẽ có trong chủ để sau)


hiểu kĩ cấu trúc dữ liệu llm trả ra

hiểu từng trường để lấy đúng khối tùy vào mục đích sử dụng
vd: có thể lấy khối input output thinking token để cho vào csdl để tính toán chi phí


output claude trả ra khi để low

{
  "id": "msg_bdrk_67b7ou3chscod7r2kwhwukogzoj66r5ymnvfzejgkfkj4r6ylbwa",
  "container": null,
  "content": [
    {
      "signature": "EsAECoQBCBQQARgCKkCKOz4wEJkQeYo1cG3thm6lpVLua2bAjxisjjVTjH7iu8DT7uh0hcrMbLA+ZkjOQH3at0c/HOr7U6DiNtSSukvlMhljbGF1ZGUtaGFpa3UtNC01LTIwMjUxMDAxOABCCHRoaW5raW5nWgw5MzYyMjgyMjg1MTaoAfDP7dgGEgwSWfpN8bNGavrsRpsaDIVxckCSQh+EJBeD6CIwAUEp+oW8bNpS1i4JYhtvKIiHRRm2aVS6OXyIJL72A5sw+zXqztjplw0MOa4c+1b+KugCGWpEHDgNhcZuAsUOMGticQTgumNZzLmKaxiKGgmqN231/sPu+NfrU14aVCcSGfzFuI8zP5eesDh1cnour8PbCO1kutOnhraxVNQ5nvbDuVlE8NO5kIdGfIN1sY8a0QUE5iIUK/+fwJekM5+yq9rT7OlY46YXam49MuBn5voB4MXdjKZeW14W36KoHX89zcYQ2mT5SCv7zxE4TSXF9uqiuj0NlENMyo7W30Y9TCh2G6Qz2OUBqsuHFmtUUiVnrKLlrsnp7zFbXQSyU3c/AxuhVBLLu3DqKXV3VxMo6g8F1nDF8RP9AKICVgtpApCznP3vbnRsOrzl1KpRBiNnSj5yMl254IlzUkrUUL8cVkkOzJuujtc3jwzz3g318SJ00EfD1Rf1CcIo3lFT0SnIYyaltSIANH1mjrBnZd2P2hjIpeHspgThcf1VFzBYO/syAg+zwSDDr/Y+UPtJ6PAb1nOWGf0uOjbwsxw8GAE=",
      "thinking": "Người dùng yêu cầu giải thích LLM là gì trong 3 câu cho sinh viên năm nhất. Tôi cần giải thích một cách đơn giản, dễ hiểu.\n\nLLM = Large Language Model\n\nTôi sẽ:\n1. Định nghĩa đơn giản\n2. Cách hoạt động cơ bản\n3. Ví dụ thực tế\n\nGiữ ngôn ngữ dễ hiểu cho sinh viên năm nhất.",
      "type": "thinking"
    },
    {
      "citations": null,
      "text": "# LLM là gì?\n\n**LLM (Large Language Model)** là một mô hình AI được huấn luyện trên lượng lớn dữ liệu văn bản từ internet để học nhận biết và dự đoán các mẫu ngôn ngữ. Nó hoạt động bằng cách xử lý từng từ một, dự đoán từ tiếp theo dựa trên những từ trước đó, giống như bạn gợi ý từ kế tiếp khi ai đó nói chuyện. Ví dụ như ChatGPT, Gemini hay Llama - chúng là những LLM có thể trả lời câu hỏi, viết bài, lập trình, v.v.",
      "type": "text"
    }
  ],
  "diagnostics": null,
  "model": "au.anthropic.claude-haiku-4-5-20251001-v1:0",
  "role": "assistant",
  "stop_details": null,
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "type": "message",
  "usage": {
    "cache_creation": {
      "ephemeral_1h_input_tokens": 0,
      "ephemeral_5m_input_tokens": 0
    },
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "inference_geo": null,
    "input_tokens": 98,
    "output_tokens": 368,
    "output_tokens_details": {
      "thinking_tokens": 153
    },
    "server_tool_use": null,
    "service_tier": "standard",
    "speed": null
  }
}
Token vào: 98, token ra: 368
Lý do dừng: end_turn

output claude trả ra khi để high

$ uv run helloclaude.py
{
  "id": "msg_bdrk_sl2mx24fu7ipqv2hzulam3qw3j42humadbspdatvtjpfbinionaa",
  "container": null,
  "content": [
    {
      "signature": "EosFCoQBCBQQARgCKkCiciAkrz44lIcUCnv8Crz5Nku/NP1qpmEkqXxvFUY5+SZpF1fWPAvQngYut6/aEVfpFuFiPB6A4NxigrH2t1mAMhljbGF1ZGUtaGFpa3UtNC01LTIwMjUxMDAxOABCCHRoaW5raW5nWgw5MzYyMjgyMjg1MTaoAZ3Q7dgGEgxKugOg3/mAemDu4ogaDP+AGQ+hGVWlsgWwqSIwS7fBgDn6xwOLvYhm5evHW4MVszjdfPCWl2cDHvZ2ln1uSb724NYgJofPgGbrAM6PKrMDUNd1RQcuqXpl55AcHDBNCX52ALJ5L0ZroiGKsgzsEBd4UtQH38dHq+mUoS0QxkWocuA4SFn1IfZzZ5k2KgezBPK7CqAsBTuyiX2ALaogvLBMeDqdIdL6KiE2tea9dnSGg4Q3MFQ3hiHmdfIPvoROzOxt1HwrQukLCE8XboBXOq+HbIuO8bXtqJuyTIMCBbc9XmfO5vXgaVyWK6bBEs3jEwMrG88SRC5IVT3DVPT7CCjKJV0lqCw7rEzkAZ5ZqDL/Yv9JIUFDFQBFYVMobQDozV0iWP6L4x/TkgjjvtCVofEmbgWidyv8zeWk411YyQBSxq5k5Q98HLYffaQ+c4iyXN9P77SXiSpsqCDYSM83Bml9q/MZV3F1QRaC5RflFPWTt+SSJuP4MqDQxbJHcgorMDe1EkWA10zQmSkz6v/sGw3kwZr4cgSO08mSSBHRjvThXRDp9fW5ZnII1ETbM6sO5nI3a0+iGhz19ifHQDD/U2UcWhkvtL8xdi/4nr2U0CzAiEqREPj69l8iLPh948mLQLXb3OGaubMZ9yht8+0gnK4zRR90KHuFKu3avBclZpjWqRvfGAE=",
      "thinking": "Người dùng yêu cầu giải thích LLM (Large Language Model) trong 3 câu cho sinh viên năm nhất. Tôi cần giải thích một cách đơn giản, dễ hiểu.\n\nLLM (Large Language Model) là:\n- Một loại trí tuệ nhân tạo\n- Được huấn luyện trên lượng lớn dữ liệu văn bản\n- Có khả năng hiểu và sinh ra ngôn ngữ\n\nTôi sẽ giải thích ngắn gọn, dễ tiếp cận.",
      "type": "thinking"
    },
    {
      "citations": null,
      "text": "# LLM là gì?\n\n**LLM (Large Language Model)** là một mô hình trí tuệ nhân tạo được huấn luyện trên một lượng khổng lồ dữ liệu văn bản từ internet. Nó học cách dự đoán từ tiếp theo dựa trên những từ trước đó, giống như bạn hoàn thành câu chuyện khi biết đầu câu.\n\nNhờ đó, LLM có thể hiểu được ý bạn và trả lời các câu hỏi, viết bài, lập trình hay thực hiện nhiều tác vụ văn bản khác. ChatGPT, Claude hay Gemini đều là những ví dụ về LLM mà bạn có thể sử dụng ngay hôm nay.",
      "type": "text"
    }
  ],
  "diagnostics": null,
  "model": "au.anthropic.claude-haiku-4-5-20251001-v1:0",
  "role": "assistant",
  "stop_details": null,
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "type": "message",
  "usage": {
    "cache_creation": {
      "ephemeral_1h_input_tokens": 0,
      "ephemeral_5m_input_tokens": 0
    },
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "inference_geo": null,
    "input_tokens": 98,
    "output_tokens": 411,
    "output_tokens_details": {
      "thinking_tokens": 173
    },
    "server_tool_use": null,
    "service_tier": "standard",
    "speed": null
  }
}
Token vào: 98, token ra: 411
Lý do dừng: end_turn


các nguyên tắc prompt enginering đã học:

nguyên tắc chỉ dẫn
dùng đuôi xml


zero shot
few shot

chain of though
đo các kết quả chain of though vs không chain of though
xem xét đặc tính, mức độ thông minh của các mô hình để áp dụng chain of though

chạy các bài code mẫu để quan sát các sự khác biệt của khác khái niệm trên khi ứng dụng vào code

mục tiêu tuần tiếp theo:

xây dựng chat box giao diện hoàn chỉnh

lưu thông tin lịch sử vào csdl sql

------------------------------------------------------------------
ngày 4

structure output

làm bài tập 2

Yêu cầu gốc của lộ trình: "viết prompt trích xuất thông tin từ 10 tin tuyển dụng thực tập thành JSON; đếm số lần model trả đúng schema và cải tiến prompt đến khi đạt 10/10". Vì structured output của API gần như luôn cho đúng schema, bài này nâng mục tiêu lên mức dùng khi đi làm: đúng schema 10/10 VÀ đúng nội dung từng trường ≥ 95%, đo bằng script tự động. Đây là phiên bản nhỏ của eval, kỹ năng sẽ quay lại ở tuần 5 (đánh giá RAG) và tuần 11 (đánh giá agent).
Bước 1. Thu thập dữ liệu (1 giờ). Copy 10 tin thực tập thật từ TopCV, ITviec, Facebook group, trang công ty vào jobs/01.txt … jobs/10.txt. Cố tình chọn đa dạng: ít nhất 2 tin tiếng Anh, 2 tin không ghi lương, 1 tin lương "thỏa thuận", 1 tin viết cẩu thả kiểu Facebook, 1 tin có nhiều vị trí.
Bước 2. Tự gán nhãn đáp án (1,5 giờ). Viết tay gold/01.json … gold/10.json theo schema JobPost. Bước này chán nhưng quan trọng nhất: khi gán nhãn bạn sẽ phát hiện chính mình cũng phân vân ("Remote 2 ngày" là hybrid hay remote?). Mỗi lần phân vân, ghi quy ước vào description của schema hoặc system prompt.
Bước 3. Viết script chấm run_eval.py (code khung bên dưới).
Bước 4. Vòng cải tiến. Chạy v1 → đọc từng trường sai → đoán nguyên nhân → sửa một thứ (prompt, description, thêm 1 ví dụ) → chạy lại. Mỗi lần sửa là một phiên bản mới.
Bước 5. Báo cáo trong README: bảng các phiên bản và điểm số, 3 lỗi thú vị nhất và cách sửa.

tự code file gửi các ttin tuyển dụng, đánh giá kết quả và tự thiết kế schema

lỗi chính gặp phải:
thiếu salary max min, claude trả kqua null khi gặp th này (đã sửa)
thiếu trường currency, claude sẽ tự động chuyển sang tiền vnd khi gặp th này (ko tối ưu nên thêm trường currency) (đã sửa)
mâu thuẫn giữa mô tả địa điểm của claude và label  

-----------------------------------------------------------------------
ngày 5
dùng và hiểu framework pydantic (dịch và xử lí json)

tìm hiểu prompt chaining

hiểu cache

hiểu cấu trúc streaming claude trả ra

uv run streaming.py
===== Sự kiện 1: message_start =====
{
  "message": {
    "id": "msg_bdrk_bgbltlp6vzfdm2w4zcdbgmxl5qmevxzl7drmfctwn3lekb6rnmnq",
    "content": [],
    "model": "anthropic.claude-haiku-4-5-20251001-v1:0",
    "role": "assistant",
    "type": "message",
    "usage": {
      "cache_creation": {
        "ephemeral_1h_input_tokens": 0,
        "ephemeral_5m_input_tokens": 0
      },
      "cache_creation_input_tokens": 0,
      "cache_read_input_tokens": 0,
      "input_tokens": 23,
      "output_tokens": 2,
      "service_tier": "standard"
    }
  },
  "type": "message_start"
}
===== Sự kiện 2: content_block_start =====
{
  "content_block": {
    "text": "",
    "type": "text"
  },
  "index": 0,
  "type": "content_block_start"
}
===== Sự kiện 3: content_block_delta =====
{
  "delta": {
    "text": "Stack (",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 4: content_block_delta =====
{
  "delta": {
    "text": "ng",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 5: content_block_delta =====
{
  "delta": {
    "text": "ă",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 6: content_block_delta =====
{
  "delta": {
    "text": "n x",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 7: content_block_delta =====
{
  "delta": {
    "text": "ế",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 8: content_block_delta =====
{
  "delta": {
    "text": "p) là một cấu",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 9: content_block_delta =====
{
  "delta": {
    "text": " trúc dữ liệ",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 10: content_block_delta =====
{
  "delta": {
    "text": "u ho",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 11: content_block_delta =====
{
  "delta": {
    "text": "ạ",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 12: content_block_delta =====
{
  "delta": {
    "text": "t động theo",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 13: content_block_delta =====
{
  "delta": {
    "text": " ng",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 14: content_block_delta =====
{
  "delta": {
    "text": "uy",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 15: content_block_delta =====
{
  "delta": {
    "text": "ên tắc",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 16: content_block_delta =====
{
  "delta": {
    "text": " LIFO (Last In First",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 17: content_block_delta =====
{
  "delta": {
    "text": " Out),",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 18: content_block_delta =====
{
  "delta": {
    "text": " t",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 19: content_block_delta =====
{
  "delta": {
    "text": "ức",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 20: content_block_delta =====
{
  "delta": {
    "text": " là ph",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 21: content_block_delta =====
{
  "delta": {
    "text": "ần",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 22: content_block_delta =====
{
  "delta": {
    "text": " t",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 23: content_block_delta =====
{
  "delta": {
    "text": "ử được",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 24: content_block_delta =====
{
  "delta": {
    "text": " th",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 25: content_block_delta =====
{
  "delta": {
    "text": "êm vào cuối c",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 26: content_block_delta =====
{
  "delta": {
    "text": "ù",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
===== Sự kiện 27: content_block_stop =====
{
  "index": 0,
  "type": "content_block_stop"
}
===== Sự kiện 28: message_delta =====
{
  "delta": {
    "stop_reason": "max_tokens"
  },
  "type": "message_delta",
  "usage": {
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "input_tokens": 23,
    "output_tokens": 60,
    "cache_creation": {
      "ephemeral_5m_input_tokens": 0,
      "ephemeral_1h_input_tokens": 0
    }
  }
}
===== Sự kiện 29: message_stop =====
{
  "type": "message_stop",
  "usage": {
    "input_tokens": 23,
    "output_tokens": 60
  }
}

cuonghuu@Miku MINGW64 /c/c/InterAI-IC/Week01-/llm-internship/bai_tap_tuan_2 (main)
$ 

vào b1 của dự án chat box

thiết lập lớp llm client (chưa xong)

----------------------------------
ngày 6

học lại kiến thức hôm qua:

streaming
khác nhau giữa stream dùng sdk và stream gốc
stream sdk
   with client.messages.stream(
        model=model,
        max_tokens=300,
        system=system_prompt,
        messages=messages,
    ) as stream:
 stream gốc
 client.messages.create(
        model=model,
        max_tokens=300,
        system=system_prompt,
        messages=messages,
        stream = true
 )

{
  "message": {
    "id": "msg_bdrk_5xpmyx5aaeinzm5zuynmyj2sztmw5p6rl5loq677q664twhtqupa",
    "content": [],
    "model": "anthropic.claude-haiku-4-5-20251001-v1:0",
    "role": "assistant",
    "type": "message",
    "usage": {
      "cache_creation": {
        "ephemeral_1h_input_tokens": 0,
        "ephemeral_5m_input_tokens": 0
      },
      "cache_creation_input_tokens": 0,
      "cache_read_input_tokens": 0,
      "input_tokens": 50,
      "output_tokens": 2,
      "service_tier": "standard"
    }
  },
  "type": "message_start"
}
{
  "content_block": {
    "text": "",
    "type": "text"
  },
  "index": 0,
  "type": "content_block_start"
}
{
  "delta": {
    "text": "X",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "X",
  "snapshot": "X"
}
{
  "delta": {
    "text": "in chào! ",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "in chào! ",
  "snapshot": "Xin chào! "
}
{
  "delta": {
    "text": "👋 ",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "👋 ",
  "snapshot": "Xin chào! 👋 "
}
{
  "delta": {
    "text": "\n\nM",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "\n\nM",
  "snapshot": "Xin chào! 👋 \n\nM"
}
{
  "delta": {
    "text": "ình là",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ình là",
  "snapshot": "Xin chào! 👋 \n\nMình là"
}
{
  "delta": {
    "text": " tr",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " tr",
  "snapshot": "Xin chào! 👋 \n\nMình là tr"
}
{
  "delta": {
    "text": "ợ giảng lập tr",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ợ giảng lập tr",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập tr"
}
{
  "delta": {
    "text": "ình,",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ình,",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình,"
}
{
  "delta": {
    "text": " s",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " s",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, s"
}
{
  "delta": {
    "text": "ẵ",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ẵ",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵ"
}
{
  "delta": {
    "text": "n sàng giúp b",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "n sàng giúp b",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp b"
}
{
  "delta": {
    "text": "ạn với",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ạn với",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với"
}
{
  "delta": {
    "text": " các câu hỏi về",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " các câu hỏi về",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về"
}
{
  "delta": {
    "text": " code",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " code",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code"
}
{
  "delta": {
    "text": ", thu",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": ", thu",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thu"
}
{
  "delta": {
    "text": "ật toán, debug",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ật toán, debug",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug"
}
{
  "delta": {
    "text": " ho",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " ho",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug ho"
}
{
  "delta": {
    "text": "ặc b",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ặc b",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc b"
}
{
  "delta": {
    "text": "ất kỳ v",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ất kỳ v",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ v"
}
{
  "delta": {
    "text": "ấn đề l",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ấn đề l",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề l"
}
{
  "delta": {
    "text": "ập trình nào.",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ập trình nào.",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào."
}
{
  "delta": {
    "text": "\n\nCó",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "\n\nCó",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó"
}
{
  "delta": {
    "text": " g",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " g",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó g"
}
{
  "delta": {
    "text": "ì m",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ì m",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì m"
}
{
  "delta": {
    "text": "ình",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ình",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình"
}
{
  "delta": {
    "text": " có",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " có",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có"
}
{
  "delta": {
    "text": " thể gi",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " thể gi",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể gi"
}
{
  "delta": {
    "text": "úp bạn h",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "úp bạn h",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn h"
}
{
  "delta": {
    "text": "ô",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "ô",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn hô"
}
{
  "delta": {
    "text": "m nay",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "m nay",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn hôm nay"
}
{
  "delta": {
    "text": " không",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": " không",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn hôm nay không"
}
{
  "delta": {
    "text": "? 😊",
    "type": "text_delta"
  },
  "index": 0,
  "type": "content_block_delta"
}
{
  "type": "text",
  "text": "? 😊",
  "snapshot": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn hôm nay không? 😊"
}
{
  "index": 0,
  "type": "content_block_stop",
  "content_block": {
    "text": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn hôm nay không? 😊",
    "type": "text"
  }
}
{
  "delta": {
    "stop_reason": "end_turn"
  },
  "type": "message_delta",
  "usage": {
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "input_tokens": 50,
    "output_tokens": 106,
    "cache_creation": {
      "ephemeral_5m_input_tokens": 0,
      "ephemeral_1h_input_tokens": 0
    }
  }
}
{
  "type": "message_stop",
  "message": {
    "id": "msg_bdrk_5xpmyx5aaeinzm5zuynmyj2sztmw5p6rl5loq677q664twhtqupa",
    "content": [
      {
        "text": "Xin chào! 👋 \n\nMình là trợ giảng lập trình, sẵn sàng giúp bạn với các câu hỏi về code, thuật toán, debug hoặc bất kỳ vấn đề lập trình nào.\n\nCó gì mình có thể giúp bạn hôm nay không? 😊",
        "type": "text"
      }
    ],
    "model": "anthropic.claude-haiku-4-5-20251001-v1:0",
    "role": "assistant",
    "stop_reason": "end_turn",
    "type": "message",
    "usage": {
      "cache_creation": {
        "ephemeral_1h_input_tokens": 0,
        "ephemeral_5m_input_tokens": 0
      },
      "cache_creation_input_tokens": 0,
      "cache_read_input_tokens": 0,
      "input_tokens": 50,
      "output_tokens": 106,
      "service_tier": "standard"
    }
  }
}



tự code llm client theo cách viết của mình (AI hỗ trợ ý tưởng chung, logic tự viết)

------------------------------

ngày 7

Hoàn thiện lớp llm client

----------------------------
Ngày 8
------------------------
Ngày 9

tối ưu lại một số phần llm client
học lại sql ( key, mối quan hệ,)
tke dữ liệu
lam quen sqlite
---------------------------
Ngày 10
Hoàn thiện giao diện Streamlit
