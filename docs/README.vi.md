# Tài liệu HiTechCloud WAF SDK

> **Chưa phát hành cho khách.** SDK này bọc API quản trị của một nút HiTechCloud WAF (SafeLine) tự vận hành, chỉ dùng nội bộ/tự host. Khách hàng HiTechCloud WAF quản lý dịch vụ qua cổng <https://portal-waf.hitechcloud.vn> và User API <https://api.hitechcloud.vn> (SDK: [hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk)). Không có host mặc định: hãy truyền base URL của nút WAF của bạn (hoặc đặt `HITECHCLOUD_WAF_URL`), nếu thiếu client báo lỗi rõ ràng.

> [English](README.md) | **Tiếng Việt**

---

Bộ SDK đa ngôn ngữ cho API quản trị HiTechCloud WAF (227 endpoint, 25 nhóm tài nguyên).

## Mục lục

- [Bắt đầu nhanh](getting-started.vi.md)
- [Xác thực](authentication.vi.md)
- [Tham chiếu API](api-reference.vi.md)
- [Xử lý lỗi](error-handling.vi.md)
- [Giới hạn tần suất](rate-limiting.vi.md)

## Liên kết

- [Đặc tả OpenAPI](../openapi.json)
- Host: nút WAF của bạn, bắt buộc (ví dụ `https://waf.example.com`)
- Kho mã: https://github.com/hitechcloudvn/hitechcloud-waf-sdk
