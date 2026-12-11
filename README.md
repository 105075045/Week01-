# Week01-
Ngày 1:
-----------------
Mục đích chung: Hiểu sơ bộ qua cách LLM vận hành
Các kiến thức đã học
Token và Tokenizer
Tại Sao Tiếng Việt lại tốn hơn Tiếng Anh
Embedding 
Transformer ( mới tiếp xúc )
cách tính chi phí claude ( phí đầu vào phí đầu ra )
bài tập thực hành helloclaude.py
mục đích: print từng dòng ra để hiểu claude nó trả những gì 
client.messages.create(...)
  → gửi system + messages tới gateway → Claude
  → tách token        (đếm vào input_tokens, tính tiền input)
  → embedding         (mỗi token thành vector + vị trí)
  → Transformer       (attention: các token hiểu ngữ cảnh lẫn nhau)
  → sinh từng token   (đếm vào output_tokens, tính tiền output)
  → dừng ở end_turn
  → trả JSON về → response → print(response.model_dump_json(indent=2))
---------------------------------------------------------------------------------------------------------------------------------
  {
  "id": "msg_bdrk_goe6kh6fwpt3d6utpci6suu3bhzmhjtmkghacsy45slc3faxjs4a",
  "container": null,
  "content": [
    {
      "signature": "Et8DCpwCCBQQARgCKkBlHE5nQ/EMcLC34qOXuxXeoHNMkddvOvncDbVaikfbURkwORVQWFhDr9vS5P9j5a2HFUyudVYbXb7XVLt21af0Mg5jbGF1ZGUtc2FmZnJvbjgAQgh0aGlua2luZ1oMOTM2MjI4MjI4NTE2qAHEl+TYBsIBPQgFEAAaDwHQSQLaigNPNwWItwQmrSACMgQScc8lOgQaaSq9QgQ4MyOKSgQ4MyOKUABaBNkF4VZgAmgBcAHaAWAKFnByZWZpeF9iZWZvcmVfYmxvY2tfdjESIM53/IIPaciSN13Zttkj4hl369lfDxXxJgywFKk7jRXnIgAyIMLAE8hqnJLiL5ZvPYYXdo+LekTJAq3MCXv6HgmK+04fSAkSDAJjNjCH0WDJfrTN1xoMS+QHOtv2UYTHNFLQIjAxCL2OSNQ/L8KP9iAwGM/OCXTCM/NI35xWZ2SncETJ5we7d6aplcsJ+eF4xVWn7y0qcId/0IX8FVqj5jmxEVo6w2T5kvUmLlKLTm4CQo7m/7noL9HfiHiICXAJ7VNsERZQccALNrMZYQTI4Y9bOenekCORHUv/oIxaRFBm4c6LXe0mbarNwiSfaruXFPCjwbO2FJo1kcqbj9gvTCTozTomK28YAQ==",
      "thinking": "",
      "type": "thinking"
    },
    {
      "citations": null,
      "text": "**LLM (Large Language Model - Mô hình ngôn ngữ lớn)** là một chương trình AI được huấn luyện trên lượng văn bản khổng lồ (sách, bài báo, website...) để học cách hiểu và tạo ra ngôn ngữ giống con người. Nó hoạt động bằng cách dự đoán từ tiếp theo trong một câu dựa trên các từ trước đó, nhờ vào mạng neural khổng lồ với hàng tỷ tham số. Ví dụ điển hình của LLM là ChatGPT, có thể trả lời câu hỏi, viết văn, dịch thuật hay giải thích kiến thức như đang làm ngay lúc này.",
      "type": "text"
    }
  ],
  "diagnostics": null,
  "model": "au.anthropic.claude-sonnet-5",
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
    "input_tokens": 76,
    "output_tokens": 289,
    "output_tokens_details": {
      "thinking_tokens": 45
    },
    "server_tool_use": null,
    "service_tier": "standard",
    "speed": null
  }
}



Content: Message(id='msg_bdrk_goe6kh6fwpt3d6utpci6suu3bhzmhjtmkghacsy45slc3faxjs4a', container=None, content=[ThinkingBlock(signature='Et8DCpwCCBQQARgCKkBlHE5nQ/EMcLC34qOXuxXeoHNMkddvOvncDbVaikfbURkwORVQWFhDr9vS5P9j5a2HFUyudVYbXb7XVLt21af0Mg5jbGF1ZGUtc2FmZnJvbjgAQgh0aGlua2luZ1oMOTM2MjI4MjI4NTE2qAHEl+TYBsIBPQgFEAAaDwHQSQLaigNPNwWItwQmrSACMgQScc8lOgQaaSq9QgQ4MyOKSgQ4MyOKUABaBNkF4VZgAmgBcAHaAWAKFnByZWZpeF9iZWZvcmVfYmxvY2tfdjESIM53/IIPaciSN13Zttkj4hl369lfDxXxJgywFKk7jRXnIgAyIMLAE8hqnJLiL5ZvPYYXdo+LekTJAq3MCXv6HgmK+04fSAkSDAJjNjCH0WDJfrTN1xoMS+QHOtv2UYTHNFLQIjAxCL2OSNQ/L8KP9iAwGM/OCXTCM/NI35xWZ2SncETJ5we7d6aplcsJ+eF4xVWn7y0qcId/0IX8FVqj5jmxEVo6w2T5kvUmLlKLTm4CQo7m/7noL9HfiHiICXAJ7VNsERZQccALNrMZYQTI4Y9bOenekCORHUv/oIxaRFBm4c6LXe0mbarNwiSfaruXFPCjwbO2FJo1kcqbj9gvTCTozTomK28YAQ==', thinking='', type='thinking'), TextBlock(citations=None, text='**LLM (Large Language Model - Mô hình ngôn ngữ lớn)** là một chương trình AI được huấn luyện trên lượng văn bản khổng lồ (sách, bài báo, website...) để học cách hiểu và tạo ra ngôn ngữ giống con người. Nó hoạt động bằng cách dự đoán từ tiếp theo trong một câu dựa trên các từ trước đó, nhờ vào mạng neural khổng lồ với hàng tỷ tham số. Ví dụ điển hình của LLM là ChatGPT, có thể trả lời câu hỏi, viết văn, dịch thuật hay giải thích kiến thức như đang làm ngay lúc này.', type='text')], diagnostics=None, model='au.anthropic.claude-sonnet-5', role='assistant', stop_details=None, stop_reason='end_turn', stop_sequence=None, type='message', usage=Usage(cache_creation=CacheCreation(ephemeral_1h_input_tokens=0, ephemeral_5m_input_tokens=0), cache_creation_input_tokens=0, cache_read_input_tokens=0, inference_geo=None, input_tokens=76, output_tokens=289, output_tokens_details=OutputTokensDetails(thinking_tokens=45), server_tool_use=None, service_tier='standard', speed=None))
**LLM (Large Language Model - Mô hình ngôn ngữ lớn)** là một chương trình AI được huấn luyện trên lượng văn bản khổng lồ (sách, bài báo, website...) để học cách hiểu và tạo ra ngôn ngữ giống con người. Nó hoạt động bằng cách dự đoán từ tiếp theo trong một câu dựa trên các từ trước đó, nhờ vào mạng neural khổng lồ với hàng tỷ tham số. Ví dụ điển hình của LLM là ChatGPT, có thể trả lời câu hỏi, viết văn, dịch thuật hay giải thích kiến thức như đang làm ngay lúc này.
Token vào: 76, token ra: 289
Lý do dừng: end_turn
---------------------------------------------------------------------------------------------------------------------------------
Ngày 2
Hiểu cơ chế transformer và attention
hiểu cách llm được tạo ra và sinh ngôn ngữ
temperatue cơ chế và ứng dụng chỉnh: t thấp thì ưu tiên chọn các token tiếp theo có chấm điểm cao trong bảng xếp hạng, t cao thì tăng cơ hội cho token xếp thấp hơn trong bảng xếp hạng
top-p cơ chế và ứng dụng: bỏ các token có chấm điểm thấp trong bxh p càng thấp thì càng cắt bỏ các token có điểm thấp càng cao càng đa dạng
top-k cơ chế và ứng dụng: chỉ giữ lại các token có điểm cao trong bxh top k càng cao thì càng đa dạng từ hơn
( mô hình claude chỉ dùng được top-k/p hoặc temperatue riêng, không dùng chúng cùng lúc được)
giới hạn llm: không nhớ ttin ( vòng lặp message list để giải quyết) , bịa đặt thông tin do thiếu dữ liệu (rag để giải quyết), thấy được lượng token nhất định (không nên nhồi nhét quá nhiều thông tin), các model phiên bản cũ hơn có thể thiếu các kiến thức 
mới do nó chỉ có kiến thức ở thời điểm đó

code: chủ yếu chỉnh các thông số temperatue, top k/p để quan sát cách claude trả lời ntn

---------------------------------------------------------------------------------------

Ngày 3

reasoning
model claude khi dùng reason sẽ không dùng dc top k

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

cơ chế reasoning
effort càng cao thì model có khả năng nháp dài hơn và lâu hơn từ đó có suy nghĩ sâu hơn
đổi lại sẽ bị chậm và tốn token hơn, sự khác biệt sẽ thấy rõ ở các bài toán phức tạp


streaming ( sẽ có trong chủ để tsau)


hiểu kĩ cấu trúc dữ liệu llm trả ra

hiểu từng trường để lấy đúng khối tùy vào mục đích sử dụng
vd: có thể lấy khối input output thinking token để cho vào csdl để tính toán chi phí

