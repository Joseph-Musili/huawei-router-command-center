from app.core.config import settings
from app.core.security import decrypt_secret
from app.router.huawei import HuaweiRouterClient

def client_for(profile):
    return HuaweiRouterClient(profile.base_url, profile.username, decrypt_secret(profile.encrypted_password), profile.verify_tls, settings.router_request_timeout_seconds)
