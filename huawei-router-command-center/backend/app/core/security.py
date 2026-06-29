from datetime import datetime, timedelta, timezone
from cryptography.fernet import Fernet
from jose import jwt
from passlib.context import CryptContext
from .config import settings
# Use bcrypt_sha256 so passwords longer than 72 bytes are supported safely.
pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")
def hash_password(value: str) -> str: return pwd_context.hash(value)
def verify_password(value: str, hashed: str) -> bool: return pwd_context.verify(value, hashed)
def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    return jwt.encode({"sub": subject, "exp": expire}, settings.secret_key, algorithm="HS256")
def _fernet() -> Fernet:
    if not settings.credential_encryption_key:
        raise RuntimeError("CREDENTIAL_ENCRYPTION_KEY is required")
    return Fernet(settings.credential_encryption_key.encode())
def encrypt_secret(value: str) -> str: return _fernet().encrypt(value.encode()).decode()
def decrypt_secret(value: str) -> str: return _fernet().decrypt(value.encode()).decode()
