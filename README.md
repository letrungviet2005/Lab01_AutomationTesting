# Toolshop Automation Testing

Bộ kiểm thử tự động cho Toolshop bằng Python, pytest và Playwright.

Cài đặt trên Windows PowerShell (Python 3.12):

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
Copy-Item .env.example .env
```

Đặt `BASE_URL`, `API_URL` và `ROUTE_PREFIX` trong `.env` theo môi trường cần chạy.
Biến môi trường trong terminal được ưu tiên. Không commit `.env`.

```powershell
pytest --collect-only -m smoke
pytest -m smoke
```

Bốn kịch bản smoke trong `tests/ui/test_smoke.py`: tìm `pliers`, thêm 3
`Claw Hammer` vào giỏ, đăng nhập bằng email không tồn tại và gửi form Contact trống.
Locator và thao tác giao diện nằm trong `pages/`; assertion nằm trong test.
