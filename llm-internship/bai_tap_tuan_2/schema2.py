Job_Description_Schema = {
    "type": "object",
    "properties": {
        "company": {
            "type": ["string", "null"],
            "description": "Tên công ty, nếu không có hoặc không được nêu rõ thì hãy để null"
        },
        "location": {
            "type": ["string", "null"],
            "description": "Lấy thông tin địa điểm từ phần location hoặc địa điểm trong JD, nếu không có thì để null"
        },
        "education": {
            "type": ["string", "null"],
            "enum": ["Trung cấp", "Cao đẳng", "Đại học", "Thạc sĩ", "Tiến sĩ", None],
            "description": "Lấy thông tin trình độ học vấn từ phần giáo dục hoặc education trong JD "
                           "và chỉ được lấy những mẫu dựa trên thông tin trên enum, "
                           "sẽ có những trường hợp yêu cầu sinh viên đang theo học năm 2-3-4 trong đại học, những trường hợp đó hãy để none"
                           "có các trường hợp nó ghi là có loại bằng cấp gì đó trở lên thì ghi loại bằng đó: ví dụ nó có xuất hiện từ đại học trở lên thì hãy ghi đại học thay vì để none"
                           "LƯU Ý: SẼ CÓ LÚC NÓ VỪA GHI BẰNG CẤP TRỞ LÊN VÀ YÊU CẦU SINH VIÊN ĐANG THEO HỌC NĂM 2-3-4 THÌ HÃY GHI NONE HOẶC BẬC ĐẠI HỌC ĐÓ MÀ HỌC SINH ĐÃ HOẢN THÀNH, VÍ DỤ: YÊU CẦU SINH VIÊN ĐANG HỌC NĂM 2-3-4 THÌ HÃY GHI NONE, CÒN NẾU NÓ GHI BẰNG CẤP TRỞ LÊN VÀ NGƯỜI ỨNG TUYỂN ĐÃ HOÀN THÀNH BẰNG ĐẠI HỌC THÌ HÃY GHI ĐẠI HỌC"
                           "nếu không có hoặc nó ghi không yêu cầu thì để null"
        },
        "positions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Tên vị trí công việc"
                    },
                    "salary_min": {
                        "type": ["integer", "null"],
                        "description": "Lương thấp nhất mỗi tháng, giữ đúng đơn vị tiền trong tin, KHÔNG quy đổi. "
                                       "Khoảng '4-10tr' thì là 4000000. Một con số thì min = max. "
                                       "Không lương/không có trợ cấp thì là 0. "
                                       "Nếu mức lương cố định không có khoảnh thì hãy ghi số đó, tuyệt đối không để null, ví dụ: lương 6000000 không có khoảng bé nhất hoặc lớn nhất thì ghi 6000000"
                                       "Thỏa thuận hoặc không nhắc đến lương thì là null"
                    },
                    "salary_max": {
                        "type": ["integer", "null"],
                        "description": "Lương cao nhất mỗi tháng, giữ đúng đơn vị tiền trong tin, KHÔNG quy đổi. "
                                       "Khoảng '4-10tr' thì là 10000000. Một con số thì min = max. "
                                       "'Từ X' không có mức trên thì là null. "
                                        "Nếu mức lương cố định không có khoảnh thì hãy ghi số đó, tuyệt đối không để null, ví dụ: lương 6000000 không có khoảng bé nhất hoặc lớn nhất thì ghi 6000000"
                                       "Không lương thì là 0. Thỏa thuận hoặc không nhắc thì là null"
                    },
                    "currency": {
                        "type": ["string", "null"],
                        "enum": ["VND", "USD", None],
                        "description": "Đơn vị tiền của lương, giữ nguyên như trong tin. "
                                       "Không lương thì là VND. "
                                       "Thỏa thuận hoặc không nhắc đến lương thì là null"
                    }
                },
                "required": ["title", "salary_min", "salary_max", "currency"]
            }
        }
    },
    "required": ["company", "location", "education", "positions"],
}