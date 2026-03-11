import pytest
import pytest_asyncio
import time
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone
from app.main import app
from app.database import get_db
from app.utils.auth import create_access_token

TEST_MONGO_URI = "mongodb://localhost:27017"
TEST_DB_NAME = "visitor_management_test_db"

_ts = str(int(time.time()))


@pytest_asyncio.fixture
async def test_db():
    client = AsyncIOMotorClient(TEST_MONGO_URI)
    db = client[TEST_DB_NAME]
    await db.users.drop()
    await db.visitors.drop()
    yield db
    await db.users.drop()
    await db.visitors.drop()
    client.close()


@pytest_asyncio.fixture
async def admin_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Admin",
        "email": f"testadmin_{_ts}@test.com",
        "password": bcrypt.hashpw("Admin@123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
        "role": "admin",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def receptionist_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Receptionist",
        "email": f"testreceptionist_{_ts}@test.com",
        "password": bcrypt.hashpw("Receptionist@123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
        "role": "receptionist",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def security_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Security",
        "email": f"testsecurity_{_ts}@test.com",
        "password": bcrypt.hashpw("Security@123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
        "role": "security",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def admin_headers(admin_user):
    token = create_access_token(
        {"sub": str(admin_user["_id"]), "role": admin_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def receptionist_headers(receptionist_user):
    token = create_access_token(
        {"sub": str(receptionist_user["_id"]), "role": receptionist_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def security_headers(security_user):
    token = create_access_token(
        {"sub": str(security_user["_id"]), "role": security_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def client(test_db):
    async def override_get_db():
        return test_db

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def sample_visitor(test_db, admin_user):
    now = datetime.now(timezone.utc)
    visitor = {
        "visitor_id": f"VIS-TEST-{_ts}",
        "name": "Sample Test Visitor",
        "email": f"sample_{_ts}@test.com",
        "phone": "+1-555-9999",
        "company": "Test Corp",
        "purpose": "meeting",
        "host_name": "Test Host",
        "host_department": "Engineering",
        "expected_date": "2026-03-15",
        "status": "pre_registered",
        "check_in_time": None,
        "check_out_time": None,
        "created_by": str(admin_user["_id"]),
        "created_by_name": "Test Admin",
        "version": 1,
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.visitors.insert_one(visitor)
    visitor["_id"] = result.inserted_id
    return visitor
