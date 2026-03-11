from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.visitor_service import VisitorService
from app.dao.visitor_dao import VisitorDAO
from app.models.schemas.visitor import VisitorCreateSchema, VisitorUpdateSchema, VisitorListParams
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class VisitorController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = VisitorDAO(db)
        self.service = VisitorService(dao)

    async def register_visitor(self, data: VisitorCreateSchema, user: dict) -> dict:
        logger.info(f"Controller: register_visitor | user={user['_id']}")
        visitor = await self.service.register_visitor(data.model_dump(), user)
        return success_response(visitor, "Visitor registered successfully")

    async def get_visitor(self, doc_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_visitor | id={doc_id} user={user['_id']}")
        visitor = await self.service.get_visitor(doc_id)
        return success_response(visitor)

    async def list_visitors(self, params: VisitorListParams, user: dict) -> dict:
        logger.info(f"Controller: list_visitors | user={user['_id']} page={params.page}")
        visitors, total = await self.service.list_visitors(
            page=params.page,
            limit=params.limit,
            status=params.status,
            date=params.date,
            host=params.host,
            search=params.search,
        )
        return paginated_response(visitors, total, params.page, params.limit)

    async def update_visitor(
        self, doc_id: str, data: VisitorUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_visitor | id={doc_id} user={user['_id']}")
        visitor = await self.service.update_visitor(doc_id, data.model_dump(), user)
        return success_response(visitor, "Visitor updated successfully")
