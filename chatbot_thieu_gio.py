import requests

URL = "http://localhost:11434/api/chat"

lich_su = [{
    "role": "system",
    "content": "Bạn là trợ lý của cửa hàng MiniShop. Trả lời ngắn gọn, lịch sự, bằng tiếng Việt. "
               "Địa chỉ cửa hàng: 12 Nguyễn Huệ, Quận 1.",
}]
lich_su.append({"role": "user", "content": "Cửa hàng mở cửa lúc mấy giờ?"})

tra_ve = requests.post(URL, json={
    "model": "gemma3:4b",
    "messages": lich_su,
    "stream": False,
}, timeout=120)
tra_ve.raise_for_status()
print("AI:", tra_ve.json()["message"]["content"])
