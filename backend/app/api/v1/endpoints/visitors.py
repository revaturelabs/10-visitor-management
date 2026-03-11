from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.visitor_controller import VisitorController
from app.models.schemas.visitor import VisitorCreateSchema, VisitorUpdateSchema, VisitorListParams

router = APIRouter(prefix="/visitors", tags=["Visitors"])


@router.post("")
async def register_visitor(
    body: VisitorCreateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = VisitorController(db)
    return await controller.register_visitor(body, current_user)


@router.get("")
async def list_visitors(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    date: Optional[str] = Query(None),
    host: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = VisitorListParams(
        page=page,
        limit=limit,
        status=status,
        date=date,
        host=host,
        search=search,
    )
    controller = VisitorController(db)
    return await controller.list_visitors(params, current_user)


@router.get("/{doc_id}")
async def get_visitor(
    doc_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = VisitorController(db)
    return await controller.get_visitor(doc_id, current_user)


@router.put("/{doc_id}")
async def update_visitor(
    doc_id: str,
    body: VisitorUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = VisitorController(db)
    return await controller.update_visitor(doc_id, body, current_user)


# --- UC-03 Stub: Check-in/Check-out Visitor ---
@router.post("/{doc_id}/check-in")
async def check_in_visitor(doc_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


@router.post("/{doc_id}/check-out")
async def check_out_visitor(doc_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Real-time Occupancy Dashboard ---
@router.get("/dashboard/occupancy")
async def occupancy_dashboard():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
