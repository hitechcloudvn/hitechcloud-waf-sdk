# Changelog

> **English** | [Tiếng Việt](CHANGELOG.vi.md)

---

All notable changes to the HiTechCloud WAF SDK are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [2.0.1] - 2026-12-29

### Fixed
- Go module path is now `github.com/hitechcloudvn/hitechcloud-waf-sdk/sdk/go/v2` (Go requires the `/v2` suffix for major version 2; `sdk/go/v2.0.0` could not be fetched from proxy.golang.org).
- Every package is versioned 2.0.1.

## [2.0.0] - 2026-12-29

### Changed (breaking)
- No default host any more. `https://vcwaf.hitechcloud.vn` and `https://vcwaf-sandbox.hitechcloud.vn` were the WAF (SafeLine) node itself, with a self-signed certificate and no customer API; the SDK must not point there by default. Every client now requires a base URL (option, or the `HITECHCLOUD_WAF_URL` environment variable) and raises a clear error when it is missing: Node.js `WafError`, Python `WafError`, PHP `WafException`, Go `ErrMissingBaseURL`, Java `IllegalArgumentException`.
- Removed the `sandbox` option (Node.js, Python, PHP), `WithSandbox`/`ProductionURL`/`SandboxURL` (Go) and `PRODUCTION_URL`/`SANDBOX_URL` (Java, PHP, Python).
- MCP server: `WAF_BASE_URL` (or `HITECHCLOUD_WAF_URL`) is required; it exits with an explanation otherwise.
- `openapi.json` server is now a `https://{host}` template; README, docs and examples use `https://waf.example.com` as a placeholder.

### Documentation
- Marked as not released for customers: customer WAF management goes through <https://portal-waf.hitechcloud.vn> and the User API <https://api.hitechcloud.vn>.

## [1.0.1] - 2026-11-16

### Fixed
- Java SDK: `WafClient` now refers to `vn.hitechcloud.waf.resources.System`
  explicitly - the bare `System` name was ambiguous with `java.lang.System`
  and broke the Maven build.
- Node.js SDK: add the missing `npm test` script and a smoke test so the
  test job runs instead of failing with "Missing script: test".
- PHP SDK: add `phpunit.xml.dist` and smoke tests so `vendor/bin/phpunit`
  runs the suite instead of printing help and failing the test job.

- Node.js SDK: run the built-in test runner as `node --test` without a path
  argument so the same command works on Node.js 18, 20 and 22.
- Python SDK: add pytest smoke tests so `pytest` collects a real suite (an
  empty suite exits with code 5 and fails the test job).

## [1.0.0] - 2026-11-01

### Added
- Initial release with 5 language SDKs (Node.js/TypeScript, Python, PHP, Go, Java).
- 227 endpoints across 25 resource groups.
- Automated CSRF -> login -> JWT authentication flow with optional TFA.
- OpenAPI 3.0 specification.
- Vietnamese documentation.
- MCP server exposing core WAF actions.
- Examples for every supported language.
