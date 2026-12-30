<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud WAF SDK: Management API client for a self-hosted HiTechCloud WAF node; not released for customers"></p>

# HiTechCloud WAF SDK

**English** · [Tiếng Việt](README.vi.md)

This SDK wraps the management API of a self-hosted HiTechCloud WAF (SafeLine) node in Node.js, Python, PHP, Go and Java. **It is not released for customers**: it is kept for internal and self-hosted use. Customers of the HiTechCloud WAF service use the [portal](https://portal-waf.hitechcloud.vn) and the User API through [hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk). There is no default host; you pass the address of your own node.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hitechcloud-waf-sdk-en.pptx), [PDF](docs/presentation/hitechcloud-waf-sdk-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What the 25 groups cover: Sites; Protection rules; Bots and challenges; Attack events; Statistics and reports; Accounts and tokens"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="CSRF token → Login → Second factor → Work"></p>

## Who this is for

[![CI](https://github.com/hitechcloudvn/hitechcloud-waf-sdk/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-waf-sdk/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Not released for customers.** The SDK is kept for internal and self-hosted use. HiTechCloud WAF customers manage their service through the portal <https://portal-waf.hitechcloud.vn> and the User API <https://api.hitechcloud.vn> (SDK: [hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk)).

The API is the one of your own WAF node: 227 endpoints in 25 groups under `/api`. Pass the base URL in the constructor or set `HITECHCLOUD_WAF_URL`; without it the client raises an error.

## Install

The packages are not on npm, PyPI, Packagist or Maven Central yet, so the short commands you may find in older pages do not work. Install from this repository:

| Language | How |
|---|---|
| Python 3.8+ | `pip install "hitechcloud-waf @ git+https://github.com/hitechcloudvn/hitechcloud-waf-sdk@v2.0.1#subdirectory=sdk/python"` |
| Go 1.21+ | `go get github.com/hitechcloudvn/hitechcloud-waf-sdk/sdk/go/v2@v2.0.1` |
| Node.js 16+ | clone, then `cd sdk/nodejs && npm install && npm run build`, and `npm install /path/to/sdk/nodejs` in your project (`@hitechcloudvn/waf-sdk`) |
| PHP 8.0+ | `composer config repositories.hitechcloud path /path/to/sdk/php && composer require "hitechcloudvn/waf-sdk:*@dev"` |
| Java 11+ | `mvn install` in `sdk/java`, then use `vn.hitechcloud:waf-sdk:2.0.1` |

## Authentication

`GET /api/open/auth/csrf` → `POST /api/open/auth/login` (returns `jwt`) → (optional) `POST /api/open/auth/tfa` → send `Authorization: Bearer <jwt>`.

Each SDK's `client.login(username, password)` helper runs these steps.

## Quick start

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

## Resource groups

| Group | Endpoints | Description |
|------|-------------|-------|
| Authentication & Token | 7 | CSRF, login, TFA, logout and API token lifecycle |
| Users & Account | 7 | Manage administrative users, TOTP and the current manager profile |
| Dynamic Authentication Defense | 25 | Authentication-defense sources, protected users, reviews and records |
| Sites (Web Services) | 41 | Protected sites, groups, proxy/origin config, logs and forwarding rules |
| Policies & Rules | 9 | Custom protection policies and rule ordering |
| Skynet AI Rules | 4 | AI-driven Skynet detection rules and switches |
| Anti-Tamper | 8 | Content anti-tamper protection per site and resource |
| ACL & Rate-Limit | 7 | Access-control / rate-limit rules and block relief |
| Challenge & Semantics | 7 | Human-verification challenge, semantic analysis and chaos protection |
| Waiting Room | 3 | Virtual waiting-room queue for traffic peaks |
| JA4 Fingerprint | 2 | JA4/JA4+ TLS client-fingerprint rules |
| Global Mode & Proxy | 6 | Global protection mode, outbound proxy and log cleanup |
| Cloud Policies | 2 | Shared cloud threat-intelligence policies |
| SSL Certificates | 4 | TLS/SSL certificate management |
| Attacks & Events | 7 | Attack events, matched rules, raw records and export |
| Security Posture | 4 | Realtime posture, per-site scoring, statistics and trends |
| Statistics | 11 | Advanced access/attack analytics and QPS |
| Reports | 4 | Scheduled / on-demand security reports |
| Alarms | 3 | Alert / notification configuration |
| Portal & Branding | 13 | Self-service portal, block pages, branding and accounts |
| Anti-Bot & Intelligence | 19 | Threat intelligence, IP groups, crawlers and behaviour/fingerprint sharing |
| Settings | 10 | Login methods, syslog, detector, downgrade and audit log |
| System | 15 | System info, edition, protocols, network proxy and helpers |
| License & Authorization | 7 | Authorization records and license status / lifecycle |
| MCP | 2 | Model Context Protocol bridge endpoints |

## Repository layout

```
sdk/          five SDKs: nodejs (TypeScript), python, php, go, java
docs/         guides in English and Vietnamese
examples/     one example per language
mcp/          MCP server (Node.js)
openapi.json  specification of the 227 endpoints
```

## Documentation

- [Getting started](docs/getting-started.md)
- [Authentication](docs/authentication.md)
- [API reference](docs/api-reference.md)
- [Error handling](docs/error-handling.md)
- [Pagination and rate limits](docs/rate-limiting.md)
- [OpenAPI specification](openapi.json)

## MCP server

[`mcp/`](mcp/README.md) holds a Node.js server that gives an AI assistant a small set of tools for this API. It runs on your machine with your own credentials.

## Development

```bash
(cd sdk/python && pip install -e ".[dev]" && pytest -q)
(cd sdk/nodejs && npm install && npm run build)
(cd sdk/go && go vet ./... && go test ./...)
```

CI also validates `openapi.json` and checks the PHP and Java SDKs.

## Support

- Email: support@hitechcloud.vn
- Issues: https://github.com/hitechcloudvn/hitechcloud-waf-sdk/issues

## License

MIT, see [LICENSE](LICENSE). © HiTechCloud Vietnam

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
