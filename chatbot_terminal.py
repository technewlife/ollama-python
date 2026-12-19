import requests

URL = "http://localhost:11434/api/chat"

lich_su = [{
    "role": "system",
    "content": "Bạn là trợ lý của cửa hàng MiniShop. Trả lời ngắn gọn, lịch sự, bằng tiếng Việt. "
               "Thông tin cửa hàng: mở cửa từ 9 giờ đến 20 giờ mỗi ngày, địa chỉ 12 Nguyễn Huệ, Quận 1. "
               "Điều gì không có trong thông tin này thì nói là bạn không biết.",
}]

print("Chat với AI trên máy bạn. Gõ 'thoat' để dừng.")
while True:
    cau_hoi = input("Bạn: ")
    if cau_hoi.strip().lower() == "thoat":
        break
    lich_su.append({"role": "user", "content": cau_hoi})
    tra_ve = requests.post(URL, json={
        "model": "gemma3:4b",
        "messages": lich_su,
        "stream": False,
    }, timeout=120)
    tra_ve.raise_for_status()
    cau_tra_loi = tra_ve.json()["message"]["content"]
    lich_su.append({"role": "assistant", "content": cau_tra_loi})
    print("AI:", cau_tra_loi)
