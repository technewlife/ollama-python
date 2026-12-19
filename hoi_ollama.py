import requests

URL = "http://localhost:11434/api/chat"


def hoi(cau_hoi, model="gemma3:4b"):
    tra_ve = requests.post(URL, json={
        "model": model,
        "messages": [{"role": "user", "content": cau_hoi}],
        "stream": False,
    }, timeout=120)
    tra_ve.raise_for_status()
    return tra_ve.json()["message"]["content"]


if __name__ == "__main__":
    print(hoi("Xin chào, bạn là ai?"))
