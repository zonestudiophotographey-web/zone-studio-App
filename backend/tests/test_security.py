import jwt

from app.core import security


def test_password_hash_and_verify() -> None:
    password = "A-long-test-password-123!"
    hashed = security.hash_password(password)

    assert hashed != password
    assert security.verify_password(password, hashed)
    assert not security.verify_password("incorrect-password", hashed)


def test_access_token_contains_subject_and_expiry(monkeypatch) -> None:
    monkeypatch.setattr(security.settings, "jwt_secret_key", "test-secret-key-that-is-at-least-32-characters-long")
    token, expires_in = security.create_access_token("42", "client")
    payload = jwt.decode(token, security.settings.jwt_secret_key, algorithms=[security.settings.jwt_algorithm])

    assert payload["sub"] == "42"
    assert payload["role"] == "client"
    assert expires_in == security.settings.access_token_expire_minutes * 60


def test_invalid_token_is_rejected(monkeypatch) -> None:
    monkeypatch.setattr(security.settings, "jwt_secret_key", "test-secret-key-that-is-at-least-32-characters-long")

    try:
        security.decode_access_token("not-a-valid-token")
    except jwt.InvalidTokenError:
        return
    raise AssertionError("Invalid token should be rejected")
