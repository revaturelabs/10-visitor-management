from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.config import settings
from app.logger import get_logger

logger = get_logger(__name__)

client: AsyncIOMotorClient | None = None
db: AsyncIOMotorDatabase | None = None


async def connect_db() -> AsyncIOMotorDatabase:
    global client, db
    client = AsyncIOMotorClient(settings.mongo_uri)
    db = client[settings.mongo_db_name]
    logger.info(f"Connected to MongoDB: {settings.mongo_db_name}")
    return db


async def disconnect_db():
    global client
    if client:
        client.close()
        logger.info("Disconnected from MongoDB")


async def get_db() -> AsyncIOMotorDatabase:
    return db


async def init_indexes(database: AsyncIOMotorDatabase):
    await database.users.create_index("email", unique=True)
    await database.users.create_index([("created_at", -1)])

    await database.visitors.create_index("visitor_id", unique=True)
    await database.visitors.create_index([("created_at", -1)])
    await database.visitors.create_index("status")
    await database.visitors.create_index("host_name")
    await database.visitors.create_index("expected_date")
    await database.visitors.create_index("purpose")

    logger.info("Database indexes initialized")
