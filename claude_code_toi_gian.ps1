# Claude Code chế độ tối giản (--bare) với model chạy trên máy, đo ngày 16/12/2026 trên card 4 GB VRAM.
# Chạy một lần: ollama create qwen3-16k -f Modelfile
# Khi hỏi, gọi rõ tên công cụ và đường dẫn đầy đủ, ví dụ:
#   Dùng công cụ Read đọc file D:/demo/hello.py, rồi trả lời một câu: chạy file đó sẽ in ra gì?
# Claude Code hỏi có dùng khóa API trong biến môi trường không: chọn Yes (khóa "ollama" chỉ là chữ cho có).
$env:ANTHROPIC_BASE_URL = "http://localhost:11434"
$env:ANTHROPIC_API_KEY = "ollama"
# Tắt phần suy nghĩ của model: đọc tệp còn vài chục giây thay vì vài phút.
$env:CLAUDE_CODE_EXTRA_BODY = '{"thinking":{"type":"disabled"}}'
# Không gửi thêm yêu cầu đặt tên phiên, để model chỉ làm một việc.
$env:CLAUDE_CODE_DISABLE_TERMINAL_TITLE = "1"
claude --bare --model qwen3-16k --tools "Read,Edit"
