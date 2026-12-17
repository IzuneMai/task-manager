from app.database.connection import SessionLocal
from app.models.workspace import Workspace
from app.models.workspace_member import WorkspaceMember
from app.models.user import User
from sqlalchemy import select

def create_workspace(name, user_id):
    db = SessionLocal()

    try:
        workspace = Workspace(
            name=name,
            created_by=user_id
        )

        db.add(workspace)
        db.flush()

        membership = WorkspaceMember(
            workspace_id=workspace.id,
            user_id=user_id,
            role="Admin"
        )

        db.add(membership)

        db.commit()
        db.refresh(workspace)

        return workspace

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

def get_user_workspaces(user_id):
    db = SessionLocal()

    try:
        query = (
            select(Workspace).join(
                    WorkspaceMember,
                    Workspace.id == WorkspaceMember.workspace_id
                ).where(
                    WorkspaceMember.user_id == user_id
                )
        )

        workspaces = db.scalars(query).all()

        return workspaces

    finally:
        db.close()

def get_workspace_by_id(workspace_id, user_id):
    db = SessionLocal()

    try:
        query = (
            select(Workspace).join(
                WorkspaceMember,
                Workspace.id == WorkspaceMember.workspace_id
            ).where(
                Workspace.id == workspace_id,
                WorkspaceMember.user_id == user_id
            )
        )

        workspace = db.scalars(query).first()

        return workspace
    finally:
        db.close()

def get_workspace_members(workspace_id, user_id):
    db = SessionLocal()

    try:
        membership = db.scalars(
            select(WorkspaceMember).where(
                WorkspaceMember.workspace_id == workspace_id,
                WorkspaceMember.user_id == user_id
            )
        ).first()

        if membership is None:
            return None

        query = (
            select(User.id, User.email, WorkspaceMember.role).join(
                WorkspaceMember,
                User.id == WorkspaceMember.user_id
            ).where(WorkspaceMember.workspace_id == workspace_id)
        )

        members = db.execute(query).all()

        return members

    finally:
        db.close()

def add_workspace_member(workspace_id, user_id, email):
    db = SessionLocal()

    try:
        admin = db.scalars(
            select(WorkspaceMember).where(
                WorkspaceMember.workspace_id == workspace_id,
                WorkspaceMember.user_id == user_id,
                WorkspaceMember.role == "Admin"
            )
        ).first()

        if admin is None:
            return None

        user = db.scalars(
            select(User).where(User.email == email)
        ).first()

        if user is None:
            return "user_not_found"

        existing_member = db.scalars(
            select(WorkspaceMember).where(
                WorkspaceMember.workspace_id == workspace_id,
                WorkspaceMember.user_id == user.id                
            )
        ).first()

        if existing_member:
            return "already_member"

        membership = WorkspaceMember(
            workspace_id = workspace_id,
            user_id = user.id,
            role = "Member"
        )

        db.add(membership)
        db.commit()
        db.refresh(membership)
        
        return membership

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()