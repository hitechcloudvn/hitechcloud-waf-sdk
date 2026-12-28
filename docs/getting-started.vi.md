# Bắt đầu nhanh

> [English](getting-started.md) | **Tiếng Việt**

---

HiTechCloud WAF là tường lửa ứng dụng web (WAF). SDK này bọc toàn bộ API quản trị
tại `https://waf.example.com/api` theo hướng đối tượng, nhóm theo tài nguyên.

## Cài đặt

### Python
```bash
pip install hitechcloud-waf
```

### Node.js / TypeScript
```bash
npm install @hitechcloudvn/waf-sdk
```

### PHP
```bash
composer require hitechcloudvn/waf-sdk
```

### Go
```bash
go get github.com/hitechcloudvn/hitechcloud-waf-sdk/sdk/go/v2
```

### Java (Maven)
```xml
<dependency>
    <groupId>vn.hitechcloud</groupId>
    <artifactId>waf-sdk</artifactId>
    <version>1.0.0</version>
</dependency>
```

## Gọi API đầu tiên

```python
from hitechcloud_waf import WafClient

client = WafClient(base_url="https://waf.example.com", username="admin", password="********")  # CSRF -> login -> JWT
print(client.sites.list())
```


## Môi trường

| Môi trường | Base URL |
|------------|----------|
| Nút WAF của bạn (bắt buộc, không có mặc định) | `https://waf.example.com/api` |
