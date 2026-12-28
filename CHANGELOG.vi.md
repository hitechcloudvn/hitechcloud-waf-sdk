# Nhật ký thay đổi

> [English](CHANGELOG.md) | **Tiếng Việt**

---

Mọi thay đổi đáng chú ý của HiTechCloud WAF SDK đều được ghi lại trong tệp này.
Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
và dự án tuân theo [Semantic Versioning](https://semver.org/).

## [2.0.1] - 2026-12-29

### Sửa lỗi
- Đường dẫn module Go nay là `github.com/hitechcloudvn/hitechcloud-waf-sdk/sdk/go/v2` (Go bắt buộc hậu tố `/v2` cho phiên bản chính 2; `sdk/go/v2.0.0` không tải được từ proxy.golang.org).
- Mọi gói lên 2.0.1.

## [2.0.0] - 2026-12-29

### Thay đổi (không tương thích ngược)
- Bỏ host mặc định. `https://vcwaf.hitechcloud.vn` và `https://vcwaf-sandbox.hitechcloud.vn` chính là nút WAF (SafeLine), cert tự ký, không có API cho khách; SDK không được trỏ vào đó mặc định. Mọi client nay bắt buộc base URL (tuỳ chọn hoặc biến môi trường `HITECHCLOUD_WAF_URL`) và báo lỗi rõ khi thiếu: Node.js `WafError`, Python `WafError`, PHP `WafException`, Go `ErrMissingBaseURL`, Java `IllegalArgumentException`.
- Bỏ tuỳ chọn `sandbox` (Node.js, Python, PHP), `WithSandbox`/`ProductionURL`/`SandboxURL` (Go) và `PRODUCTION_URL`/`SANDBOX_URL` (Java, PHP, Python).
- MCP server: bắt buộc `WAF_BASE_URL` (hoặc `HITECHCLOUD_WAF_URL`), thiếu thì thoát kèm giải thích.
- `openapi.json`: server thành mẫu `https://{host}`; README, docs, ví dụ dùng `https://waf.example.com` làm chỗ giữ.

### Tài liệu
- Ghi rõ chưa phát hành cho khách: khách quản lý WAF qua <https://portal-waf.hitechcloud.vn> và User API <https://api.hitechcloud.vn>.

## [1.0.1] - 2026-11-16

### Đã sửa
- SDK Java: `WafClient` giờ tham chiếu tường minh
  `vn.hitechcloud.waf.resources.System` - tên `System` bị mơ hồ với
  `java.lang.System` nên build Maven thất bại.
- SDK Node.js: thêm script `npm test` còn thiếu và smoke test để bước test
  chạy thay vì fail với "Missing script: test".
- SDK PHP: thêm `phpunit.xml.dist` và smoke test để `vendor/bin/phpunit`
  chạy bộ test thay vì in help và fail job test.

- SDK Node.js: chạy test runner tích hợp bằng `node --test` không kèm đối số
  đường dẫn để cùng một lệnh chạy được trên Node.js 18, 20 và 22.
- SDK Python: thêm smoke test pytest để `pytest` có bộ test thật (bộ test rỗng
  thoát mã 5 và fail job test).

## [1.0.0] - 2026-11-01

### Thêm
- Phát hành đầu tiên với 5 SDK ngôn ngữ (Node.js/TypeScript, Python, PHP, Go, Java).
- 227 endpoint thuộc 25 nhóm tài nguyên.
- Luồng xác thực tự động CSRF -> login -> JWT với TFA tuỳ chọn.
- Đặc tả OpenAPI 3.0.
- Tài liệu tiếng Việt.
- Máy chủ MCP cung cấp các thao tác WAF cốt lõi.
- Ví dụ cho mọi ngôn ngữ được hỗ trợ.
