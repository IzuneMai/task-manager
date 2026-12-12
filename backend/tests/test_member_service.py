import pytest

from app.services.member_service import (
    create_member,
    get_members,
    get_member_by_id,
    delete_member_by_id,
    update_member_by_id
)

from app.views.member import MemberCreate

def test_create_member():
    member = create_member("Alex")

    assert member.id is not None
    assert member.name == "Alex"

def test_get_members():
    create_member("Alex")
    create_member("Maria")

    members = get_members()

    assert len(members) == 2
    assert members[0].name == "Alex"
    assert members[1].name == "Maria"

def test_get_member_by_id():
    member = create_member("Alex")

    found_member = get_member_by_id(member.id)

    assert found_member.id == member.id
    assert found_member.name == "Alex"

def test_get_member_invalid_id():
    with pytest.raises(IndexError):
        get_member_by_id(9999)

def test_delete_member_by_id():
    member = create_member("Alex")

    deleted_member = delete_member_by_id((member.id))

    assert deleted_member.id == member.id
    assert deleted_member.name == "Alex"
    assert len(get_members()) == 0

def test_delete_member_invalid_id():
    with pytest.raises(IndexError):
        delete_member_by_id(9999)

def test_update_member_by_id():
    member = create_member("Alex")

    updated = update_member_by_id(member.id, "Alexander")

    assert updated.id == member.id
    assert updated.name == "Alexander"

def test_update_member_invalid_id():
    with pytest.raises(IndexError):
        update_member_by_id(9999, "Alexander")

def test_create_member_with_empty_name():
    with pytest.raises(ValueError):
        MemberCreate(name="")

def test_create_member_only_spaces():
    with pytest.raises(ValueError):
        MemberCreate(name="    ")