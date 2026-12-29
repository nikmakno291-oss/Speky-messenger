import os
import threading
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash
from fastapi import HTTPException, status

_password_hash = PasswordHash.recommended()
try:
    _hash_concurrency = int(os.getenv("PASSWORD_HASH_CONCURRENCY", "2"))
except ValueError:
    _hash_concurrency = 2
_password_hash_slots = threading.BoundedSemaphore(max(1, min(_hash_concurrency, 8)))

JWT_SECRET = os.getenv("JWT_SECRET", "")
JWT_ALGORITHM = "HS256"
TOKEN_MINUTES = int(os.getenv("TOKEN_MINUTES", "10080"))


def hash_password(password: str) -> str:
    # Bound simultaneous Argon2 operations to avoid memory spikes on small hosts.
    with _password_hash_slots:
        return _password_hash.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        with _password_hash_slots:
            return _password_hash.verify(password, password_hash)
    except Exception:
        return False


def create_token(user_id: int) -> str:
    if len(JWT_SECRET) < 32:
        raise RuntimeError("JWT_SECRET must contain at least 32 characters")
    now = datetime.now(timezone.utc)
    return jwt.encode(
        {"sub": str(user_id), "iat": now, "exp": now + timedelta(minutes=TOKEN_MINUTES)},
        JWT_SECRET,
        algorithm=JWT_ALGORITHM,
    )


def decode_token(token: str) -> int:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return int(payload["sub"])
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )
