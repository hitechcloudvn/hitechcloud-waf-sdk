<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="SDK HiTechCloud WAF: Client cho API quản trị của nút HiTechCloud WAF tự vận hành; chưa phát hành cho khách"></p>

# SDK HiTechCloud WAF

[English](README.md) · **Tiếng Việt**

SDK này bọc API quản trị của một nút HiTechCloud WAF (SafeLine) tự vận hành, cho Node.js, Python, PHP, Go và Java. **SDK chưa phát hành cho khách hàng**: chỉ giữ để dùng nội bộ và tự host. Khách hàng của dịch vụ HiTechCloud WAF dùng [cổng quản trị](https://portal-waf.hitechcloud.vn) và User API qua [hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk). SDK không có host mặc định; bạn truyền địa chỉ nút của mình.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-waf-sdk-vi.pptx), [PDF](docs/presentation/hitechcloud-waf-sdk-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="25 nhóm endpoint gồm những gì: Site; Luật bảo vệ; Bot và thử thách; Sự kiện tấn công; Thống kê và báo cáo; Tài khoản và token"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Token CSRF → Đăng nhập → Lớp thứ hai → Làm việc"></p>

## Dành cho ai

[![CI](https://github.com/hitechcloudvn/hitechcloud-waf-sdk/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-waf-sdk/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Chưa phát hành cho khách hàng.** SDK chỉ dùng nội bộ và tự host. Khách hàng HiTechCloud WAF quản lý dịch vụ qua cổng <https://portal-waf.hitechcloud.vn> và User API <https://api.hitechcloud.vn> (SDK: [hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk)).

API ở đây là API của chính nút WAF bạn vận hành: 227 endpoint trong 25 nhóm, dưới tiền tố `/api`. Truyền base URL khi tạo client hoặc đặt `HITECHCLOUD_WAF_URL`; thiếu giá trị này client sẽ báo lỗi.

## Cài đặt

Các gói chưa có trên npm, PyPI, Packagist hay Maven Central nên các lệnh cài ngắn trong tài liệu cũ chưa chạy được. Hãy cài từ kho mã này:

| Ngôn ngữ | Cách cài |
|---|---|
| Python 3.8+ | `pip install "hitechcloud-waf @ git+https://github.com/hitechcloudvn/hitechcloud-waf-sdk@v2.0.1#subdirectory=sdk/python"` |
| Go 1.21+ | `go get github.com/hitechcloudvn/hitechcloud-waf-sdk/sdk/go/v2@v2.0.1` |
| Node.js 16+ | clone kho mã, chạy `cd sdk/nodejs && npm install && npm run build`, rồi `npm install /đường/dẫn/sdk/nodejs` trong dự án của bạn (`@hitechcloudvn/waf-sdk`) |
| PHP 8.0+ | `composer config repositories.hitechcloud path /path/to/sdk/php && composer require "hitechcloudvn/waf-sdk:*@dev"` |
| Java 11+ | `mvn install` trong `sdk/java`, rồi dùng `vn.hitechcloud:waf-sdk:2.0.1` |

## Xác thực

`GET /api/open/auth/csrf` → `POST /api/open/auth/login` (nhận `jwt`) → (tuỳ chọn) `POST /api/open/auth/tfa` → gửi `Authorization: Bearer <jwt>`.

Hàm `client.login(username, password)` của mỗi SDK làm hết các bước này.

## Bắt đầu nhanh

### Node.js / TypeScript
```ts
import { WafClient } from "@hitechcloudvn/waf-sdk";
const client = new WafClient({ baseUrl: "https://waf.example.com", username: "admin", password: "********" });
await client.login("admin", "********");
console.log(await client.sites.list());
```

### Python
```python
from hitechcloud_waf import WafClient
client = WafClient(base_url="https://waf.example.com", username="admin", password="********")
print(client.sites.list())
```

### PHP
```php
use HiTechCloud\WAF\WafClient;
$client = new WafClient(['base_url' => 'https://waf.example.com', 'username' => 'admin', 'password' => '********']);
print_r($client->sites->list());
```

### Go
```go
client, _ := waf.NewClient(waf.WithBaseURL("https://waf.example.com"), waf.WithCredentials("admin", "********"))
sites, _ := client.Sites.List(nil)
```

### Java
```java
WafClient client = new WafClient(null, "https://waf.example.com", 30, 3);
client.login("admin", "********", null);
client.sites().list(null);
```

## Nhóm tài nguyên

| Nhóm | Số endpoint | Mô tả |
|---|---:|---|
| Xác thực và token | 7 | CSRF, đăng nhập, hai lớp, đăng xuất và vòng đời API token |
| Người dùng và tài khoản | 7 | Người dùng quản trị, TOTP và hồ sơ của người đang đăng nhập |
| Bảo vệ xác thực động | 25 | Nguồn, người dùng được bảo vệ, duyệt và bản ghi |
| Site (dịch vụ web) | 41 | Site được bảo vệ, nhóm, cấu hình proxy và máy chủ gốc, log, luật chuyển tiếp |
| Policy và luật | 9 | Policy tự đặt và thứ tự luật |
| Luật Skynet AI | 4 | Luật phát hiện bằng AI và công tắc bật tắt |
| Chống sửa đổi nội dung | 8 | Bảo vệ nội dung theo site và tài nguyên |
| ACL và giới hạn tần suất | 7 | Luật truy cập, giới hạn tần suất và gỡ chặn |
| Thử thách và ngữ nghĩa | 7 | Kiểm tra người thật, phân tích ngữ nghĩa, bảo vệ bằng xáo trộn |
| Phòng chờ | 3 | Hàng đợi khi lượng truy cập tăng cao |
| Vân tay JA4 | 2 | Luật theo vân tay TLS JA4/JA4+ |
| Chế độ chung và proxy | 6 | Chế độ bảo vệ chung, proxy đi ra và dọn log |
| Policy đám mây | 2 | Policy dùng chung từ nguồn tình báo |
| Chứng chỉ SSL | 4 | Quản lý chứng chỉ TLS/SSL |
| Tấn công và sự kiện | 7 | Sự kiện tấn công, luật khớp, bản ghi thô và xuất tệp |
| Tình trạng an ninh | 4 | Tình trạng hiện tại, điểm từng site, thống kê và xu hướng |
| Thống kê | 11 | Phân tích truy cập, tấn công và QPS |
| Báo cáo | 4 | Báo cáo định kỳ hoặc theo yêu cầu |
| Cảnh báo | 3 | Cấu hình cảnh báo và thông báo |
| Cổng và nhận diện | 13 | Cổng tự phục vụ, trang chặn, nhận diện và tài khoản |
| Chống bot và tình báo | 19 | Nguồn tình báo, nhóm IP, crawler, chia sẻ hành vi và vân tay |
| Cài đặt | 10 | Cách đăng nhập, syslog, bộ phát hiện, hạ cấp và nhật ký kiểm toán |
| Hệ thống | 15 | Thông tin hệ thống, phiên bản, giao thức, proxy mạng và công cụ phụ |
| Giấy phép và uỷ quyền | 7 | Bản ghi uỷ quyền, trạng thái và vòng đời giấy phép |
| MCP | 2 | Endpoint cầu nối Model Context Protocol |

## Cấu trúc kho mã

```
sdk/          năm SDK: nodejs (TypeScript), python, php, go, java
docs/         hướng dẫn tiếng Anh và tiếng Việt
examples/     mỗi ngôn ngữ một ví dụ
mcp/          máy chủ MCP (Node.js)
openapi.json  đặc tả của 227 endpoint
```

## Tài liệu

- [Bắt đầu nhanh](docs/getting-started.vi.md)
- [Xác thực](docs/authentication.vi.md)
- [Tham chiếu API](docs/api-reference.vi.md)
- [Xử lý lỗi](docs/error-handling.vi.md)
- [Phân trang và giới hạn tần suất](docs/rate-limiting.vi.md)
- [Đặc tả OpenAPI](openapi.json)

## Máy chủ MCP

[`mcp/`](mcp/README.vi.md) là máy chủ Node.js cung cấp cho trợ lý AI một số công cụ gọi API này. Máy chủ chạy trên máy bạn, bằng thông tin xác thực của bạn.

## Phát triển

```bash
(cd sdk/python && pip install -e ".[dev]" && pytest -q)
(cd sdk/nodejs && npm install && npm run build)
(cd sdk/go && go vet ./... && go test ./...)
```

CI còn kiểm tra `openapi.json` và các SDK PHP, Java.

## Hỗ trợ

- Email: support@hitechcloud.vn
- Issues: https://github.com/hitechcloudvn/hitechcloud-waf-sdk/issues

## Giấy phép

MIT, xem [LICENSE](LICENSE). © HiTechCloud Vietnam

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.vi.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.vi.md)
