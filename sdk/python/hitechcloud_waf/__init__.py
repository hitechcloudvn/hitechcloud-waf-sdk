"""
HiTechCloud WAF SDK for Python

SDK for the management API of a self-hosted HiTechCloud WAF (SafeLine) node; not released for
customers. Customer WAF management goes through https://portal-waf.hitechcloud.vn and the
User API https://api.hitechcloud.vn. 227 endpoints across 25 resource groups.

    from hitechcloud_waf import WafClient

    client = WafClient(base_url="https://waf.example.com", username="admin", password="********")
    sites = client.sites.list()
"""

__version__ = "2.0.0"
__author__ = "HiTechCloud Vietnam"
__email__ = "support@hitechcloud.vn"

from .client import WafClient
from .exceptions import (
    WafError,
    AuthenticationError,
    AuthorizationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
    ServerError,
)

__all__ = [
    "WafClient",
    "WafError",
    "AuthenticationError",
    "AuthorizationError",
    "NotFoundError",
    "RateLimitError",
    "ValidationError",
    "ServerError",
]
