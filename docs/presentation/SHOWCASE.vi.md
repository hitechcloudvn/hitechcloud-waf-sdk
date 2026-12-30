<p align="center"><img src="images/banner-vi.png" alt="SDK HiTechCloud WAF"></p>

# Showcase: SDK HiTechCloud WAF

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Client cho API quản trị của nút HiTechCloud WAF tự vận hành; chưa phát hành cho khách.

Tải về: [PowerPoint](hitechcloud-waf-sdk-vi.pptx) · [PDF](hitechcloud-waf-sdk-vi.pdf)

## Dành cho người tự vận hành nút WAF

| Trước đây | Với dự án này |
| --- | --- |
| Đăng nhập cần token CSRF, mật khẩu và có thể thêm mã | login() thực hiện cả ba yêu cầu |
| Sửa luật bằng tay trên từng site | Viết script cho site, luật và danh sách truy cập |
| Thiếu host thì gửi nhầm chỗ | Không có base URL, client dừng và báo lỗi rõ |

## 25 nhóm endpoint gồm những gì

<img src="images/features-vi.png" alt="Site; Luật bảo vệ; Bot và thử thách; Sự kiện tấn công; Thống kê và báo cáo; Tài khoản và token">

## Một phiên làm việc bắt đầu ra sao

<img src="images/flow-vi.png" alt="Token CSRF → Đăng nhập → Lớp thứ hai → Làm việc">

## Mỗi ngôn ngữ một thư mục

| Thành phần | Nhiệm vụ |
| --- | --- |
| Node.js / TypeScript | sdk/nodejs, Node.js 16 trở lên |
| Python | sdk/python, Python 3.8 trở lên |
| PHP | sdk/php, PHP 8.0 trở lên |
| Go | sdk/go, đường dẫn module kết thúc bằng /v2, Go 1.21 trở lên |
| Java | sdk/java, Java 11 trở lên |
| mcp, openapi.json | Máy chủ MCP cho trợ lý AI và đặc tả API |

## Kết nối tới nút của bạn

1. Chuẩn bị địa chỉ và tài khoản trên nút của bạn
2. Cài SDK từ kho mã này
3. Đặt HITECHCLOUD_WAF_URL, đăng nhập và liệt kê site

```bash
git clone https://github.com/hitechcloudvn/hitechcloud-waf-sdk
cd hitechcloud-waf-sdk && pip install ./sdk/python
export WAF_PASSWORD=...
python3 - <<'PY'
import os
from hitechcloud_waf import WafClient
client = WafClient(base_url="https://waf.example.com",
                   username="admin",
                   password=os.environ["WAF_PASSWORD"])
print(client.sites.list())
PY
```

## Đọc trước khi dùng

- **Chưa phát hành cho khách.** Nếu dùng dịch vụ WAF của HiTechCloud, hãy dùng cổng quản trị hoặc hitechcloud-sdk
- **Chưa có trên registry công khai.** Cài từ git tag hoặc build từ mã nguồn; README ghi lệnh cho từng ngôn ngữ
- **Thay đổi có hiệu lực ngay.** Luật áp vào lưu lượng thật của nút; hãy thử trên site thử nghiệm

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-waf-sdk-vi.pdf)
