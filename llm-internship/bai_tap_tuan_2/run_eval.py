import json
from pathlib import Path

BASE = Path(__file__).parent

# TODO 1: đọc label.json và output/ket_qua.json thành 2 list
dap_an  = json.loads((BASE / "label.json").read_text(encoding="utf-8"))
ket_qua = json.loads((BASE / "output" / "ket_qua.json").read_text(encoding="utf-8"))

# TODO 2: lấy danh sách tên file jd_*.txt đã sắp xếp (để in ra cho dễ đọc)
ten_file = sorted((BASE / "data").glob("jd_*.txt"))
dung, tong = 0, 0

# TODO 3: duyệt song song 3 danh sách
# Gợi ý: zip(ten_file, dap_an, ket_qua)
for ten, da, kq in zip(ten_file, dap_an, ket_qua):
    loi = []

    # TODO 4: so 3 trường company, location, education
    #         đúng thì dung += 1, sai thì thêm 1 dòng mô tả vào loi
    #         mỗi trường đều tong += 1
    for truong in ["company", "location", "education"]:
        if da.get(truong) == kq.get(truong):
            dung += 1
        else:
            loi.append(f"{truong}: Expected {da.get(truong)}, got {kq.get(truong)}")
        tong += 1

    da_luong = [(p["salary_min"], p["salary_max"], p["currency"]) for p in da["positions"]]
    kq_luong = [(p.get("salary_min"), p.get("salary_max"), p.get("currency")) for p in kq.get("positions", [])]
    if da_luong == kq_luong:
        dung += 1
    else:
        loi.append(f"salary: Expected {da_luong}, got {kq_luong}")
    tong += 1

    # TODO 6: in tên file kèm ✓ (không lỗi) hoặc ✗, rồi in từng dòng lỗi
    if loi:
        print(f"{ten.name} ✗")
        for l in loi:
            print(f"  {l}")
    else:
        print(f"{ten.name} ✓")

# TODO 7: in tổng điểm dạng "Tổng: 34/40 trường đúng"
print(f"Tổng: {dung}/{tong} trường đúng")