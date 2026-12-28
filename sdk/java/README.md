# HiTechCloud WAF SDK (Java)

> **English** | [Tiếng Việt](README.vi.md)

---

```xml
<dependency>
    <groupId>vn.hitechcloud</groupId>
    <artifactId>waf-sdk</artifactId>
    <version>2.0.1</version>
</dependency>
```

```java
import vn.hitechcloud.waf.WafClient;
import java.util.Map;

WafClient client = new WafClient(null, "https://waf.example.com", 30, 3);   // then login:
client.login("admin", "********", null);  // CSRF -> login -> JWT
// or: new WafClient("EXISTING_JWT", "https://waf.example.com", 30, 3);

Map<String, Object> sites = client.sites().list(null);
Map<String, Object> site = client.sites().get("123", null);
client.statistics().qps(null);
```
