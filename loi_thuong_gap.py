import requests


def thu(url, model):
    try:
        tra_ve = requests.post(url, json={
            "model": model,
            "messages": [{"role": "user", "content": "Xin chào"}],
            "stream": False,
        }, timeout=30)
        tra_ve.raise_for_status()
        return "OK"
    except requests.exceptions.ConnectionError:
        return "Không kết nối được: Ollama chưa chạy, hoặc sai cổng."
    except requests.exceptions.HTTPError as loi:
        return f"Ollama báo lỗi {loi.response.status_code}: {loi.response.text}"
    except requests.exceptions.Timeout:
        return "Chờ quá lâu, model chưa trả lời kịp."


print("1.", thu("http://localhost:11500/api/chat", "gemma3:1b"))
print("2.", thu("http://localhost:11434/api/chat", "model-khong-ton-tai"))
