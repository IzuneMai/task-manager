from app.database.connection import SessionLocal
from app.models.member import Member
from sqlalchemy import select

def create_member(name):
    db = SessionLocal()

    member = Member(name=name)

    db.add(member)
    db.commit()
    db.refresh(member)
    db.close()

    return member

def get_members():
    db = SessionLocal()

    members = db.scalars(select(Member)).all()

    db.close()

    return members

def get_member_by_id(member_id):
    db = SessionLocal()

    member = db.scalars(
        select(Member).where(Member.id == member_id)
    ).first()

    db.close()

    if member is None:
        raise IndexError("Member not found")

    return member

def delete_member_by_id(member_id):
    db = SessionLocal()

    member = db.scalars(
        select(Member).where(Member.id == member_id)
    ).first()

    if member is None:
        db.close()
        raise IndexError("Member not found")

    db.delete(member)
    db.commit()
    db.close()

    return member

def update_member_by_id(member_id, name):
    db = SessionLocal()

    member = db.scalars(
        select(Member).where(Member.id == member_id)
    ).first()

    if member is None:
        db.close()
        raise IndexError("Member not found")

    member.name = name

    db.commit()
    db.refresh(member)
    db.close()

    return member