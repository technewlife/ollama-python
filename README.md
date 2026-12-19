# ollama-python

Mã nguồn của video **"Python gọi AI trên máy: chatbot, đọc hóa đơn và Claude Code"** (kênh TechNewLife).
Video này nối tiếp video cài đặt Ollama. Mọi tệp ở đây đã chạy thật trên máy trong video (card 4 GB VRAM, Windows).

Đăng ký kênh: https://www.youtube.com/@TechNewLife?sub_confirmation=1

## Chuẩn bị

```powershell
ollama pull gemma3:4b      # model đọc được cả ảnh
ollama pull qwen3:8b       # model cho phần Claude Code
pip install requests pillow
```

## Các tệp, theo thứ tự trong video

| Tệp | Làm gì |
| --- | --- |
| `hoi_ollama.py` | Gọi Ollama bằng `requests`, hỏi một câu |
| `loi_thuong_gap.py` | Các lỗi thường gặp khi gọi: sai tên model, chưa bật Ollama |
| `stream_tung_manh.py` | Hiện câu trả lời dần như ChatGPT (`stream`) |
| `don_hang.json`, `tom_tat_don_hang.py` | Đơn hàng mẫu và đưa cho model tóm tắt |
| `tri_an_khach.py` | Code cộng tiền từng khách, model chỉ viết lời cảm ơn |
| `trich_json.py` | Ép model trả đúng khuôn JSON (`format`) |
| `tao_hoa_don.py`, `hoa_don.png`, `hoa_don_nghieng.png` | Hóa đơn mẫu (dữ liệu bịa) để thử đọc ảnh |
| `doc_hoa_don.py`, `doc_hoa_don_nghieng.py` | Đọc hóa đơn bằng ảnh, code tự cộng lại tiền |
| `chat_nhieu_luot.py` | Nhớ cuộc trò chuyện bằng cách gửi lại lịch sử |
| `chatbot_terminal.py`, `chatbot_thieu_gio.py` | Chatbot cửa hàng MiniShop; bản thiếu giờ mở cửa để thấy lỗi |
| `Modelfile`, `claude_code_toi_gian.ps1` | Claude Code trên card 4 GB: bản `qwen3-16k` và lệnh chạy tối giản |
| `hello.py` | Tệp ba dòng dùng để thử Claude Code |

Tạo model 16K cho Claude Code (chạy một lần): `ollama create qwen3-16k -f Modelfile`.

## Lưu ý

- Khóa API `ollama` trong `claude_code_toi_gian.ps1` chỉ là chữ cho đủ thủ tục, không phải khóa thật.
- Thời gian trong video (2 phút 26 giây, khoảng 20 giây) đo trên một máy cụ thể, máy bạn sẽ khác.
