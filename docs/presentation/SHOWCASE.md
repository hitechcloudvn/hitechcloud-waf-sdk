<p align="center"><img src="images/banner-en.png" alt="HiTechCloud WAF SDK"></p>

# HiTechCloud WAF SDK: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Management API client for a self-hosted HiTechCloud WAF node; not released for customers.

Download: [PowerPoint](hitechcloud-waf-sdk-en.pptx) · [PDF](hitechcloud-waf-sdk-en.pdf)

## For operators of their own node

| Before | With this project |
| --- | --- |
| Login needs a CSRF token, a password and maybe a code | login() performs the three requests for you |
| Rules are changed by hand on every site | Script sites, rules and access lists |
| A missing host sends requests to the wrong place | Without a base URL the client stops with a clear error |

## What the 25 groups cover

<img src="images/features-en.png" alt="Sites; Protection rules; Bots and challenges; Attack events; Statistics and reports; Accounts and tokens">

## How a session starts

<img src="images/flow-en.png" alt="CSRF token → Login → Second factor → Work">

## One folder per language

| Part | What it does |
| --- | --- |
| Node.js / TypeScript | sdk/nodejs, Node.js 16 or newer |
| Python | sdk/python, Python 3.8 or newer |
| PHP | sdk/php, PHP 8.0 or newer |
| Go | sdk/go, module path ends in /v2, Go 1.21 or newer |
| Java | sdk/java, Java 11 or newer |
| mcp, openapi.json | MCP server for AI assistants and the API specification |

## Connect to your node

1. Prepare the address and an account of your node
2. Install the SDK from this repository
3. Set HITECHCLOUD_WAF_URL, log in and list the sites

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

## Read this first

- **Not released for customers.** If you use the hosted WAF service, use the portal or hitechcloud-sdk instead
- **Not on public registries yet.** Install from the git tag or build from source; the README lists the command for each language
- **Changes are live.** Rules apply to real traffic of your node; try them on a test site

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-waf-sdk-en.pdf)
