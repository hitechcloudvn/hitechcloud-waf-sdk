# HiTechCloud WAF SDK (PHP)

> **English** | [Tiếng Việt](README.vi.md)

---

```bash
composer require hitechcloudvn/waf-sdk
```

```php
use HiTechCloud\WAF\WafClient;

$client = new WafClient([
    'base_url' => 'https://waf.example.com',
    'username' => 'admin',
    'password' => '********',
]);

$sites = $client->sites->list();
$site = $client->sites->get('123');
$client->policies->create(['name' => 'block-sqli']);
$client->statistics->qps();
```

