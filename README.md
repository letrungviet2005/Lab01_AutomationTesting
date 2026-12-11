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

## Báo cáo Sprint 2B: BDD và CI

### Mục tiêu và kịch bản

Luồng nghiệp vụ: tìm sản phẩm → chọn số lượng → thêm vào giỏ → kiểm tra sản phẩm,
số lượng, tiền dòng và tổng giỏ. Feature nằm tại `tests/bdd/features/cart.feature`;
step definition tại `tests/bdd/test_cart.py`, dùng lại `HomePage`, `ProductPage`,
`CartPage`. Locator vẫn chỉ nằm trong `pages/`.

`Scenario Outline` chạy một lần cho mỗi dòng `Examples`; `<keyword>`, `<product>`,
`<quantity>` được thay bằng dữ liệu dưới đây. `target_fixture` truyền trang sản
phẩm, đơn giá và trang giỏ hàng giữa các bước.

| keyword | product | quantity | Kiểm tra chính |
| --- | --- | --- | --- |
| pliers | Combination Pliers | 1 | Đúng sản phẩm, số lượng 1; tiền dòng = đơn giá × 1; tổng = tổng tiền dòng |
| hammer | Claw Hammer | 3 | Đúng sản phẩm, số lượng 3; tiền dòng = đơn giá × 3; tổng = tổng tiền dòng |

Ngoài ra kiểm tra caption tìm kiếm, tên sản phẩm trước khi thêm và badge đúng số
lượng trước khi mở giỏ. Tiền được so bằng `pytest.approx` để xử lý sai số số thực.
`pytest.ini` dùng `bdd_features_base_dir = tests/bdd/features`.

### Toolshop cục bộ và lệnh chạy

Cần Docker Desktop chạy Linux containers. Thư mục `toolshop/` gồm
`docker-compose.yml`, `nginx.conf`, `start.sh`, dùng image Testsmith `sprint5:2.5`.
Chạy bằng Git Bash trên Windows hoặc Bash trên Linux/macOS:

```bash
bash toolshop/start.sh
```

Script dựng các container, chờ MariaDB, nạp lại dữ liệu seed và chờ UI/API sẵn
sàng. Chỉ dùng môi trường này cho kiểm thử nội bộ. Nạp seed sẽ đặt lại dữ liệu
trong các container Toolshop của dự án.

Trong PowerShell, sau khi bật `.venv`, đặt URL cục bộ rồi chạy:

```powershell
$env:BASE_URL = 'http://localhost:4200'
$env:API_URL = 'http://localhost:8091'
$env:ROUTE_PREFIX = ''
pytest tests/bdd --collect-only -q
pytest tests/bdd -v
pytest
```

Kết quả thực tế ngày 11/12/2026, Windows, Python 3.12.10, Chromium, Toolshop Docker
cục bộ; lượt BDD bật thêm `--tracing on --html=report-bdd.html --self-contained-html`:

```text
pytest tests/bdd --collect-only -q
2 tests collected in 0.07s

pytest tests/bdd -v --tracing on --html=report-bdd.html --self-contained-html
2 passed in 11.51s

pytest
collected 6 items
6 passed in 8.85s
```

Bộ hiện tại gồm 4 smoke test Sprint 1 và 2 trường hợp BDD. Trên Toolshop PROD,
BDD đạt `2 passed in 59.74s`, toàn bộ đạt `6 passed in 22.91s` cùng ngày.

### GitHub Actions và bằng chứng

[![CI](https://github.com/letrungviet2005/Lab01_AutomationTesting/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/letrungviet2005/Lab01_AutomationTesting/actions/workflows/ci.yml)

[![CI nhánh Sprint 2B](https://github.com/letrungviet2005/Lab01_AutomationTesting/actions/workflows/ci.yml/badge.svg?branch=sprint-2%2Fbdd-ci)](https://github.com/letrungviet2005/Lab01_AutomationTesting/actions?query=branch%3Asprint-2%2Fbdd-ci)

Badge theo dõi `main`; khi PR còn chờ merge, xem lượt chạy trên PR để biết kết quả
của mã nguồn mới. Không dùng badge `main` để kết luận CI trên PR.
Badge đầu hiện `no status` vì workflow chưa vào `main`; badge thứ hai theo dõi
nhánh Sprint 2B. Sau khi merge, đối chiếu lượt chạy mới trên `main`.

Workflow `.github/workflows/ci.yml` có 3 trigger: push vào `main`, `pull_request`,
`workflow_dispatch`. Ma trận chạy trên `ubuntu-latest` với Chromium, Firefox,
WebKit; `fail-fast: false`, giới hạn 25 phút mỗi job. CI dựng Toolshop riêng, nạp
seed, chờ dịch vụ và dùng `BASE_URL=http://localhost:4200`,
`API_URL=http://localhost:8091`. Nhánh Sprint 2B chạy toàn bộ `pytest`, không lọc
`-m smoke`; dùng 2 worker và tối đa 1 lần chạy lại theo mẫu lớp.

Mỗi job luôn upload artifact riêng `report-chromium`, `report-firefox`,
`report-webkit`, giữ 7 ngày. Artifact chứa `report.html` tự chứa và
`test-results/` (trace, screenshot khi lỗi). Tải tại Actions → lượt chạy →
Artifacts, giải nén ngoài repo, mở `report.html`; mở trace bằng:

```powershell
playwright show-trace <thu-muc-da-giai-nen>/test-results/<ten-test>/trace.zip
```

Có thể tạo trace minh họa cục bộ bằng `pytest tests/bdd -v --tracing on`.
Không commit `.env`, `.venv/`, `test-results/` hay `report*.html`.

Lượt [CI của PR Sprint 2B #2](https://github.com/letrungviet2005/Lab01_AutomationTesting/actions/runs/48720905078)
đã xanh cả ba job; đã tải và đọc từng artifact, mỗi báo cáo HTML có 6 test pass.
Do tất cả test đều pass, các artifact của lượt này chỉ có `report.html`;
`retain-on-failure` không giữ trace của test xanh.

![CI xanh trên PR Sprint 2B, đủ Chromium Firefox WebKit](docs/images/ci-pr-green.png)

Ảnh trên chụp lượt `48720905078`, commit `ee60e18`, nhánh `sprint-2/bdd-ci`, sự kiện
`pull_request`; đây là CI trên PR, chưa phải CI trên `main`.

![Trace Viewer mở trace BDD giỏ hàng cục bộ](docs/images/trace-viewer.png)

Ảnh Trace Viewer lấy từ lượt cục bộ `pytest tests/bdd -v --tracing on` đã đạt
`2 passed in 11.51s`, Toolshop Docker. Kịch bản `hammer / Claw Hammer / 3` hiển
thị các thao tác và giỏ hàng: đơn giá `$11.48`, tiền dòng và tổng `$34.44`.
Đây là trace test pass được bật để minh họa, không phải trace lỗi CI.

Bài cá nhân buổi 3 đã có [PR #1](https://github.com/letrungviet2005/toolshop-practice/pull/1)
và [lượt CI ba trình duyệt xanh](https://github.com/letrungviet2005/toolshop-practice/actions/runs/48720425115).
Lệnh cục bộ `pytest tests/buoi3 -v` đạt `6 passed in 40.76s` trên PROD; workflow
cá nhân chạy các bài đã hoàn thành `tests/buoi1 tests/buoi3`.

### Bảo vệ main và các PR phụ thuộc

`main` yêu cầu Pull Request, một approval của thành viên khác và ba status check
thực tế: `test (chromium)`, `test (firefox)`, `test (webkit)`. Áp dụng cả quản trị
viên; PR phải cập nhật theo nhánh đích, approval cũ bị hủy khi có thay đổi mới.

[PR Sprint 1 #1](https://github.com/letrungviet2005/Lab01_AutomationTesting/pull/1)
chưa merge. CI nền đã được bổ sung trên nhánh Sprint 1 để PR này có ba check hợp
lệ. Nhánh `sprint-2/bdd-ci` dựa trên `sprint-1/smoke-tests` và PR BDD tạm nhắm
nhánh này để tách diff. Sau khi PR #1 có approval hợp lệ và merge, chuyển đích PR
BDD [#2](https://github.com/letrungviet2005/Lab01_AutomationTesting/pull/2) sang `main`,
kiểm tra lại diff và CI rồi mới review/merge. Không merge PR BDD
vào nhánh Sprint 1. CI trên `main` và ảnh xanh trên `main` chỉ được xác nhận sau
khi merge; nếu cần cập nhật ảnh, dùng PR README riêng.

### Kiểm tra nửa đầu Sprint 2

Đối chiếu `docs/sprint-2.md` của repo lớp và các nhánh/PR hiện có ngày 11/12/2026:

| Yêu cầu | Trạng thái đã xác minh |
| --- | --- |
| Ít nhất 5 test API, gồm JSON/4xx/token/POST+GET | Chưa có `tests/api/` trong repo nhóm |
| 2 test route | Chưa có test chặn ảnh/giả lập phản hồi |
| 2 test parametrize, một đọc JSON/CSV | Chưa có test dữ liệu này hoặc `data/search_keywords.json` trong repo nhóm |
| 2 scope fixture và ít nhất 3 marker | Đã có session/function và marker smoke/ui/api/bdd cùng các marker khác |
| Đăng nhập một lần bằng storage_state, dùng lại trong UI test | Fixture đã có; chưa có test nhóm sử dụng `logged_in_page` |
| 12 test UI phủ đủ 6 nhóm chức năng | Hiện 4 smoke + 2 trường hợp BDD; chưa đủ 12, chưa có test bộ lọc |
| PR nửa đầu Sprint 2 có review và merge | Chưa có PR triển khai API/route/UI bổ sung trên GitHub |

Sprint 2B không thay thế các phần còn thiếu của nửa đầu Sprint 2.
