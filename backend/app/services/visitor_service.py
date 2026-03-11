from app.dao.visitor_dao import VisitorDAO
from app.exceptions import (
    ResourceNotFoundException,
    ConflictException,
    ValidationException,
    ForbiddenException,
)
from app.models.domain.visitor import VALID_STATUS_TRANSITIONS
from app.utils.id_generator import generate_visitor_id
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)

REGISTER_ROLES = ["admin", "receptionist"]


class VisitorService:
    def __init__(self, dao: VisitorDAO):
        self.dao = dao

    async def register_visitor(self, data: dict, user: dict) -> dict:
        logger.info(f"Registering visitor | user={user['_id']} name={data['name']}")

        if user.get("role") not in REGISTER_ROLES:
            raise ForbiddenException("register visitors — only admin and receptionist roles allowed")

        visitor_id = generate_visitor_id()
        while await self.dao.find_by_visitor_id_exists(visitor_id):
            visitor_id = generate_visitor_id()

        now = utc_now()
        visitor_doc = {
            "visitor_id": visitor_id,
            "name": data["name"],
            "email": data["email"],
            "phone": data["phone"],
            "company": data["company"],
            "purpose": data["purpose"],
            "host_name": data["host_name"],
            "host_department": data["host_department"],
            "expected_date": data["expected_date"],
            "status": "pre_registered",
            "check_in_time": None,
            "check_out_time": None,
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(visitor_doc)
        logger.info(f"Visitor registered | visitor_id={visitor_id}")
        return self._serialize(result)

    async def get_visitor(self, doc_id: str) -> dict:
        logger.info(f"Fetching visitor | id={doc_id}")
        visitor = await self.dao.find_by_id(doc_id)
        if not visitor:
            logger.warning(f"Visitor not found | id={doc_id}")
            raise ResourceNotFoundException("Visitor", doc_id)
        return self._serialize(visitor)

    async def list_visitors(
        self,
        page: int,
        limit: int,
        status: str | None = None,
        date: str | None = None,
        host: str | None = None,
        search: str | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing visitors | page={page} limit={limit} status={status}")
        filter_dict: dict = {}
        if status:
            filter_dict["status"] = status
        if date:
            filter_dict["expected_date"] = date
        if host:
            filter_dict["host_name"] = {"$regex": host, "$options": "i"}
        if search:
            filter_dict["$or"] = [
                {"name": {"$regex": search, "$options": "i"}},
                {"company": {"$regex": search, "$options": "i"}},
                {"visitor_id": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        visitors = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(v) for v in visitors], total

    async def update_visitor(self, doc_id: str, data: dict, user: dict) -> dict:
        logger.info(f"Updating visitor | id={doc_id} user={user['_id']}")

        if user.get("role") not in REGISTER_ROLES:
            raise ForbiddenException("update visitors — only admin and receptionist roles allowed")

        version = data.pop("version")
        existing = await self.dao.find_by_id(doc_id)
        if not existing:
            logger.warning(f"Visitor not found for update | id={doc_id}")
            raise ResourceNotFoundException("Visitor", doc_id)

        if "status" in data and data["status"]:
            current_status = existing["status"]
            new_status = data["status"]
            allowed = VALID_STATUS_TRANSITIONS.get(current_status, [])
            if new_status not in allowed:
                msg = f"Cannot transition from '{current_status}' to '{new_status}'"
                logger.warning(f"Invalid status transition | {msg}")
                raise ValidationException(msg)

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(doc_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={doc_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Visitor updated | id={doc_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        if doc.get("check_in_time"):
            doc["check_in_time"] = doc["check_in_time"].isoformat()
        if doc.get("check_out_time"):
            doc["check_out_time"] = doc["check_out_time"].isoformat()
        return doc
