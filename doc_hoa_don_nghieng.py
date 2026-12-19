import base64
import json
import requests

URL = "http://localhost:11434/api/chat"

with open("hoa_don_nghieng.png", "rb") as tep:
    anh = base64.b64encode(tep.read()).decode()

khuon = {
    "type": "object",
    "properties": {
        "mon_hang": {"type": "array", "items": {
            "type": "object",
            "properties": {"ten": {"type": "string"}, "so_luong": {"type": "integer"}, "thanh_tien": {"type": "integer"}},
            "required": ["ten", "so_luong", "thanh_tien"]}},
        "tong_cong": {"type": "integer"},
    },
    "required": ["mon_hang", "tong_cong"],
}

tra_ve = requests.post(URL, json={
    "model": "gemma3:4b",
    "messages": [{"role": "user", "content": "Đọc hóa đơn trong ảnh.", "images": [anh]}],
    "format": khuon,
    "options": {"temperature": 0},
    "stream": False,
}, timeout=300)  # đọc ảnh lâu hơn
tra_ve.raise_for_status()
hoa_don = json.loads(tra_ve.json()["message"]["content"])

for mon in hoa_don["mon_hang"]:
    print(mon["ten"], "|", mon["so_luong"], "|", mon["thanh_tien"])
cong = sum(mon["thanh_tien"] for mon in hoa_don["mon_hang"])
print("AI đọc tổng cộng:", hoa_don["tong_cong"])
print("Code cộng lại:", cong, "→", "TỔNG KHỚP" if cong == hoa_don["tong_cong"] else "TỔNG LỆCH, cần xem lại")
