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

nội dung cần tìm hiểu thêm:
reasoning
streaming
hiểu kĩ cấu trúc dữ liệu llm trả ra
