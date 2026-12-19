import json
import requests

URL = "http://localhost:11434/api/chat"
thu_khach = "Chào shop, mình là Lan, muốn đặt 2 áo thun size M giao về quận 3, số điện thoại 0901234567."

khuon = {
    "type": "object",
    "properties": {
        "ten": {"type": "string"},
        "so_luong": {"type": "integer"},
        "san_pham": {"type": "string"},
        "noi_giao": {"type": "string"},
        "so_dien_thoai": {"type": "string"},
    },
    "required": ["ten", "so_luong", "san_pham", "noi_giao", "so_dien_thoai"],
}

tra_ve = requests.post(URL, json={
    "model": "gemma3:4b",
    "messages": [{
        "role": "user",
        "content": "Trích thông tin đơn hàng từ tin nhắn sau.\n" + thu_khach,
    }],
    "format": khuon,
    "options": {"temperature": 0},
    "stream": False,
}, timeout=120)
tra_ve.raise_for_status()
don = json.loads(tra_ve.json()["message"]["content"])
print(don)
print("Khách tên:", don["ten"], "| số lượng:", don["so_luong"])
