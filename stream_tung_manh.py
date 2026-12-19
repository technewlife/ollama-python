import json
import requests

URL = "http://localhost:11434/api/chat"

with requests.post(URL, json={
    "model": "gemma3:4b",
    "messages": [{"role": "user", "content": "Viết một lời chào khách dài ba câu cho cửa hàng quần áo."}],
    "stream": True,
}, stream=True, timeout=120) as tra_ve:
    tra_ve.raise_for_status()
    for dong in tra_ve.iter_lines():
        if dong:
            manh = json.loads(dong)
            print(manh["message"]["content"], end="", flush=True)
print()
