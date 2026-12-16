import pytest
from app.services.token_service import (
    create_access_token,
    decode_access_token
)

def test_create_access_token():
    data = {"sub": "1"}

    token = create_access_token(data)

    assert token is not None
    assert isinstance(token, str)

def test_decode_access_token():
    data = {"sub": "1"}

    token = create_access_token(data)
    payload = decode_access_token(token)

    assert payload is not None
    assert payload["sub"] == "1"

def test_decode_invalid_token():
    token = "invalid.token.value"

    payload = decode_access_token(token)

    assert payload is None