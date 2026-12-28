# EN: Smoke tests - the SDK package imports and exposes its public API.
# VI: Smoke test - gói SDK import được và khai báo API công khai.
from hitechcloud_waf import WafClient
from hitechcloud_waf.exceptions import WafError


def test_main_client_is_loadable():
    """EN: WafClient can be imported. / VI: Import được WafClient."""
    assert callable(WafClient)


def test_exception_hierarchy_is_loadable():
    """EN: WafError is the base exception. / VI: WafError là ngoại lệ gốc."""
    assert issubclass(WafError, Exception)


def test_base_url_is_required(monkeypatch):
    """EN: No default host. / VI: Không có host mặc định, phải truyền base_url."""
    import pytest

    monkeypatch.delenv("HITECHCLOUD_WAF_URL", raising=False)
    with pytest.raises(WafError, match="base URL is required"):
        WafClient()
    assert WafClient(base_url="https://waf.example.com")
    monkeypatch.setenv("HITECHCLOUD_WAF_URL", "https://waf.example.com")
    assert WafClient()
