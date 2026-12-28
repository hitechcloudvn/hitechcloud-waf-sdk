# HiTechCloud WAF SDK Documentation

> **Not released for customers.** This SDK wraps the management API of a self-hosted HiTechCloud WAF (SafeLine) node; it is kept for internal and self-hosted use. HiTechCloud WAF customers manage their service through the portal <https://portal-waf.hitechcloud.vn> and the User API <https://api.hitechcloud.vn> (SDK: [hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk)). There is no default host: pass the base URL of your own node (or set `HITECHCLOUD_WAF_URL`); the client raises a clear error otherwise.

> **English** | [Tiếng Việt](README.vi.md)

---

Multi-language SDK suite for the HiTechCloud WAF administration API (227 endpoints, 25 resource groups).

## Table of contents

- [Quick start](getting-started.md)
- [Authentication](authentication.md)
- [API reference](api-reference.md)
- [Error handling](error-handling.md)
- [Rate limiting](rate-limiting.md)

## Links

- [OpenAPI specification](../openapi.json)
- Host: your own WAF node, required (e.g. `https://waf.example.com`)
- Repository: https://github.com/hitechcloudvn/hitechcloud-waf-sdk
