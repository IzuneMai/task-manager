from app.core.security import hash_password, verify_password


def test_hash_password():
    password = "MyPassword123"

    hashed_password = hash_password(password)

    assert hashed_password != password
    assert verify_password(password, hashed_password)


def test_verify_wrong_password():
    password = "MyPassword123"

    hashed_password = hash_password(password)

    assert not verify_password("WrongPassword", hashed_password)