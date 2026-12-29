------------------------------------
Ngày 10
------------------------------------
Ngày 11
Đọc lại embedding (lý thuyết)
Chọn mô hình embedding(lý thuyết)
chạy thử và tìm hiểu cách mô hình nó tính toán và trả kết quả (độ tương đồng cosine, chuẩn hóa vecto về 1, chuyển đổi vecto, argmax) 
Model	Chạy ở đâu	Số chiều	Giới hạn mỗi đoạn	Lưu ý
BGE-M3 (bge)	Máy bạn	1024	8192 token	Lựa chọn chính của lộ trình; tải khoảng 2,3 GB; không cần tiền tố
multilingual-e5-small (e5)	Máy bạn	384	512 token	Nhẹ, cho máy yếu; bắt buộc thêm query:  và passage: 
gemini-embedding-2	API Google	3072 (giảm được)	8192 token	Không tốn RAM; tài liệu bị gửi ra ngoài
-----------------------------------
Ngày 12
Triển Khai embedding và chạy thử
Code làm đọc pdf là làm sạch
Tìm hiểu qua phương pháp chunking