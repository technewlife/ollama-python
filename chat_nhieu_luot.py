import requests

URL = "http://localhost:11434/api/chat"
MODEL = "gemma3:4b"


def gui(tin_nhan):
    tra_ve = requests.post(URL, json={
        "model": MODEL,
        "messages": tin_nhan,
        "stream": False,
    }, timeout=120)
    tra_ve.raise_for_status()
    return tra_ve.json()["message"]["content"]


# Cách 1: mỗi lần gửi chỉ có MỘT câu hỏi, nên model không nhớ gì
gui([{"role": "user", "content": "Tên mình là Nam, nhớ giúp mình nhé."}])
print("Không gửi lịch sử:")
print(gui([{"role": "user", "content": "Mình tên gì?"}]))

# Cách 2: chương trình tự giữ lịch sử rồi gửi lại cả cuộc trò chuyện
lich_su = [{"role": "user", "content": "Tên mình là Nam, nhớ giúp mình nhé."}]
lich_su.append({"role": "assistant", "content": gui(lich_su)})
lich_su.append({"role": "user", "content": "Mình tên gì?"})
print("\nCó gửi lịch sử:")
print(gui(lich_su))
