import json
from hoi_ollama import hoi

with open("don_hang.json", encoding="utf-8") as tep:
    don_hang = json.load(tep)

cau_hoi = (
    "Đây là các đơn hàng của cửa hàng MiniShop:\n"
    + json.dumps(don_hang, ensure_ascii=False)
    + "\nKhách nào mua nhiều tiền nhất? Trả lời một câu ngắn."
)

print(hoi(cau_hoi))
