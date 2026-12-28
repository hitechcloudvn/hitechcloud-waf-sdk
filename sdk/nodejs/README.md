# HiTechCloud WAF SDK (Node.js / TypeScript)

> **English** | [Tiếng Việt](README.vi.md)

---

```bash
npm install @hitechcloudvn/waf-sdk
```

```ts
import { WafClient } from "@hitechcloudvn/waf-sdk";

const client = new WafClient({ baseUrl: "https://waf.example.com", username: "admin", password: "********" });
await client.login("admin", "********"); // CSRF -> login -> JWT

const sites = await client.sites.list();
const site = await client.sites.get("123");
await client.policies.create({ name: "block-sqli" });
await client.statistics.qps();
```

