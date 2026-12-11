# Toolshop Automation Testing

## Báo cáo Sprint 1

Mục tiêu: áp dụng Page Object Model (POM) để triển khai bộ smoke test cho
Toolshop bằng Python, pytest và Playwright. URL môi trường được cấu hình qua
`.env`; mỗi test dùng một browser context riêng để tách trạng thái giỏ hàng.

### Thành viên và quyền truy cập

Trạng thái được kiểm tra qua GitHub ngày 11/12/2026:

| Tài khoản GitHub | Vai trò / quyền | Trạng thái đã xác minh |
| --- | --- | --- |
| `letrungviet2005` | Chủ repo, quản trị | Có quyền quản trị repo |
| `meomeohuhu` | Được mời quyền ghi | Lời mời đang chờ chấp nhận; chưa có trong danh sách collaborator |
| `DinhDuong1610` | Được mời quyền ghi | Lời mời đang chờ chấp nhận; chưa có trong danh sách collaborator |

Repo nhóm: [Lab01_AutomationTesting](https://github.com/letrungviet2005/Lab01_AutomationTesting),
chế độ Public. Kiểm tra lời mời tại [Settings → Collaborators](https://github.com/letrungviet2005/Lab01_AutomationTesting/settings/access).

### Cấu trúc bộ kiểm thử

```text
pages/
  base_page.py
  home_page.py
  product_page.py
  cart_page.py
  login_page.py
  contact_page.py
  account_page.py
tests/ui/test_smoke.py
conftest.py
pytest.ini
requirements.txt
.env.example
```

- `pages/`: locator và thao tác giao diện của từng trang. `BasePage` chứa phần
  dùng chung như điều hướng, badge giỏ hàng và toast; các trang khác kế thừa lớp này.
- `tests/ui/test_smoke.py`: bốn kịch bản smoke; gọi Page Object và dùng assertion
  kiểm tra kết quả. Mỗi test có marker `smoke`, `ui` và docstring mô tả mục tiêu,
  điều kiện, kết quả mong đợi.
- `conftest.py`: đọc `.env`, cung cấp fixture và URL môi trường, cấu hình thuộc tính
  `data-test` cho Playwright và thời gian chờ assertion.
- `pytest.ini`: khai báo marker và tùy chọn pytest; bật kiểm tra marker hợp lệ.
- `requirements.txt`: phiên bản thư viện; `.env.example`: mẫu cấu hình môi trường.

### Page Object Model trong repo

Test mô tả kịch bản và kết quả mong đợi; Page Object giữ locator và thao tác với
giao diện. Khi locator thay đổi, cập nhật lớp trang tương ứng trong `pages/`.
Page Object không chứa assertion; không dùng chờ cố định trong test hoặc lớp trang.
Các hành động trả về Page Object để có thể gọi nối tiếp.

Ví dụ từ `test_add_three_claw_hammers_updates_cart_badge`:

```python
product = HomePage(page).open().open_product("Claw Hammer")
expect(product.name).to_have_text("Claw Hammer")
product.add_to_cart(quantity=3)
expect(product.toast).to_contain_text("Product added to shopping cart")
expect(product.cart_quantity).to_have_text("3")
```

`HomePage.open_product()` mở sản phẩm và trả về `ProductPage`.
`ProductPage.add_to_cart()` thao tác số lượng và nút thêm vào giỏ;
test kiểm tra đúng tên sản phẩm, thông báo thành công và badge bằng `3`.

### Bốn kịch bản smoke

Các hàm test nằm trong [tests/ui/test_smoke.py](tests/ui/test_smoke.py).

| Kịch bản / hàm test | Thao tác chính | Kết quả mong đợi theo code |
| --- | --- | --- |
| Tìm kiếm — `test_search_pliers_shows_only_matching_products` | Mở trang chủ, tìm `pliers`, chờ tìm kiếm hoàn tất | Caption chứa `pliers`; kết quả không rỗng; mọi tên sản phẩm đều chứa `pliers`, không phân biệt hoa thường |
| Thêm vào giỏ — `test_add_three_claw_hammers_updates_cart_badge` | Mở `Claw Hammer`, thêm số lượng `3` | Tên đúng `Claw Hammer`; toast chứa `Product added to shopping cart`; badge giỏ hàng hiện `3` |
| Đăng nhập sai — `test_login_nonexistent_email_shows_error` | Đăng nhập bằng email không tồn tại `nobody-here@example.com` và mật khẩu thử nghiệm | Hiện `Invalid email or password`; URL vẫn kết thúc bằng `/auth/login` |
| Liên hệ trống — `test_empty_contact_form_shows_required_errors` | Mở Contact, không điền trường nào, bấm Send | Hiện cả `Subject is required` và `Message is required` |

Test đăng nhập sai dùng email thử nghiệm không tồn tại, tránh khóa tài khoản dùng
chung của lớp.

### Cài đặt và chạy kiểm thử

Yêu cầu Python 3.12 và Git. Trên Windows PowerShell, tại thư mục gốc repo:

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

Nếu không kích hoạt môi trường ảo, có thể chạy trực tiếp:

```powershell
.\.venv\Scripts\pytest.exe -m smoke
```

Kết quả chạy thực tế ngày 11/12/2026 trên Windows, Python 3.12.10, pytest 9.2.0,
Playwright 1.64.1, Chromium, môi trường Toolshop PROD
(`BASE_URL=https://practicesoftwaretesting.com`):

```text
pytest -m smoke
collected 4 items
tests\ui\test_smoke.py ....                                              [100%]
4 passed in 12.21s
```

### Quy trình làm việc nhóm

- Phát triển trên nhánh `sprint-1/smoke-tests`, push thay đổi và cập nhật
  [PR #1](https://github.com/letrungviet2005/Lab01_AutomationTesting/pull/1) vào `main`.
- Quy tắc bảo vệ `main` đã được xác minh: bắt buộc Pull Request và ít nhất một
  lượt Approve; áp dụng cả với quản trị viên. Approval cũ bị hủy khi có commit mới.
- Một thành viên khác trực tiếp đọc thay đổi và bấm Approve sau commit cuối.
  Chỉ merge khi đã có approval hợp lệ và GitHub cho phép merge.
- Trang PR #1 là nơi xem trạng thái review và merge hiện tại.

### Bài thực hành cá nhân buổi 1

Repo riêng: [letrungviet2005/toolshop-practice](https://github.com/letrungviet2005/toolshop-practice).
Repo này chứa bài thực hành buổi 1, tách khỏi bốn smoke test của repo nhóm.
Lệnh chạy tại thư mục gốc repo cá nhân:

```powershell
pytest tests/buoi1
```

Kết quả chạy thực tế ngày 11/12/2026 trên mã nguồn đã push tại commit
[`c1e9bf5`](https://github.com/letrungviet2005/toolshop-practice/commit/c1e9bf5b0678bde1e16325c13f252c6e63e4205a),
cùng môi trường Windows, Python 3.12.10 và Chromium:

```text
pytest tests/buoi1
collected 13 items
tests\buoi1\test_b1_pom.py .........                                     [ 69%]
tests\buoi1\test_b1_spaghetti.py ....                                    [100%]
13 passed in 44.71s
```

**`13 passed` là kết quả bài thực hành buổi 1 trong repo cá nhân**: 9 trường hợp
POM và 4 test mẫu, khác với `4 passed` của bộ smoke trong repo nhóm.
Lượt chạy đầu sau khi push có 4 lỗi timeout và 9 test pass; kiểm tra riêng
`/status` của API cũng bị timeout. Sau khi API phản hồi HTTP 200 trở lại, chạy lại
toàn bộ được kết quả trên mà không sửa mã hoặc assertion. Các bộ test dùng site
PROD công cộng nên cần kiểm tra kết nối khi gặp timeout.
