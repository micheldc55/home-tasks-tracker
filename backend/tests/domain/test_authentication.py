from datetime import datetime, timedelta

from pytest import fixture

from domain.authentication import AuthCredentials, SessionToken


@fixture
def auth_credentials() -> AuthCredentials:
    return AuthCredentials(
        user_id="123",
        username="testuser",
        password_hash="hashed_password_string"
    )


@fixture
def session_token() -> SessionToken:
    return SessionToken(
        user_id="123",
        token="testtoken",
        expires_at=datetime.now() + timedelta(days=1)
    )


def test_auth_credentials_valid(auth_credentials: AuthCredentials):
    assert isinstance(auth_credentials, AuthCredentials)
    assert auth_credentials.user_id == "123"
    assert auth_credentials.username == "testuser"
    assert auth_credentials.password_hash is not None

def test_session_token_valid(session_token: SessionToken):
    assert isinstance(session_token, SessionToken)
    assert session_token.user_id == "123"
    assert session_token.token == "testtoken"
    assert session_token.expires_at is not None

def test_session_token_is_valid(session_token: SessionToken):
    assert session_token.is_valid()
    assert not session_token.is_expired()

def test_session_token_is_expired(session_token: SessionToken):
    future_date = datetime.now() + timedelta(days=2)
    assert not session_token.is_valid(future_date)
    assert session_token.is_expired(future_date)