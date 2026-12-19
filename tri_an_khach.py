import json
from hoi_ollama import hoi

with open("don_hang.json", encoding="utf-8") as tep:
    don_hang = json.load(tep)

tong = {}
for don in don_hang:
    tong[don["khach"]] = tong.get(don["khach"], 0) + don["tong"]

khach_top = max(tong, key=tong.get)
so_tien = f"{tong[khach_top]:,}".replace(",", ".")
print(f"{khach_top} mua nhiều nhất: {so_tien} đồng")
print(hoi(f"Viết đúng một lời cảm ơn dài hai câu gửi khách {khach_top}, "
          f"người đã mua tổng cộng {so_tien} đồng ở MiniShop."))
