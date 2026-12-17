from fastapi import APIRouter, Depends, HTTPException
from app.core.auth import get_current_user
from app.views.workspace import (
    WorkspaceCreate,
    WorkspaceResponse,
    WorkspaceMemberAdd
)
from app.services.workspace_service import (
    create_workspace, 
    get_user_workspaces,
    get_workspace_members,
    add_workspace_member
)

router = APIRouter(
    prefix="/workspaces",
    tags=["Workspaces"]
)

@router.post("/", response_model=WorkspaceResponse, status_code=201)
def create_new_workspace(
    data: WorkspaceCreate,
    current_user = Depends(get_current_user)
):
    workspace = create_workspace(
        name = data.name,
        user_id = current_user.id
    )

    return workspace

@router.get("/", response_model=list[WorkspaceResponse])
def get_workspaces(current_user=Depends(get_current_user)):
    workspaces = get_user_workspaces(current_user.id)

    return workspaces

@router.get("/{workspace_id}/members")
def get_members(
    workspace_id: int,
    current_user = Depends(get_current_user)
):
    members = get_workspace_members(
        workspace_id,
        current_user.id
    )

    if members is None:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this workspace"
        )

    return [
        {
            "id": member.id,
            "email": member.email,
            "role": member.role
        }
        for member in members
    ]


@router.post("/{workspace_id}/members", status_code=201)
def add_member(
    workspace_id: int,
    data: WorkspaceMemberAdd,
    current_user=Depends(get_current_user)
):
    result = add_workspace_member(
        workspace_id=workspace_id,
        user_id=current_user.id,
        email=data.email
    )

    if result is None:
        raise HTTPException(
            status_code=403,
            detail="Only workspace admins can add members"
        )

    if result == "user_not_found":
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if result == "already_member":
        raise HTTPException(
            status_code=409,
            detail="User is already a member"
        )

    return {
        "message": "Member added successfully",
        "user_id": result.user_id,
        "role": result.role
    }
