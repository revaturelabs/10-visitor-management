import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone


MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "visitor_management_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "Front Desk Receptionist",
        "email": "receptionist@test.com",
        "password": "Receptionist@123",
        "role": "receptionist",
    },
    {
        "name": "Security Guard",
        "email": "security@test.com",
        "password": "Security@123",
        "role": "security",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed visitors
    visitors = [
        {
            "visitor_id": "VIS-20260301-0001",
            "name": "John Smith",
            "email": "john.smith@acme.com",
            "phone": "+1-555-0101",
            "company": "Acme Corp",
            "purpose": "meeting",
            "host_name": "Sarah Johnson",
            "host_department": "Engineering",
            "expected_date": "2026-03-01",
            "status": "pre_registered",
            "check_in_time": None,
            "check_out_time": None,
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk Receptionist",
            "version": 1,
        },
        {
            "visitor_id": "VIS-20260301-0002",
            "name": "Emily Davis",
            "email": "emily.davis@techstart.io",
            "phone": "+1-555-0102",
            "company": "TechStart Inc",
            "purpose": "interview",
            "host_name": "Michael Brown",
            "host_department": "Human Resources",
            "expected_date": "2026-03-01",
            "status": "checked_in",
            "check_in_time": datetime(2026, 3, 1, 9, 15, tzinfo=timezone.utc),
            "check_out_time": None,
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk Receptionist",
            "version": 2,
        },
        {
            "visitor_id": "VIS-20260302-0001",
            "name": "Robert Wilson",
            "email": "r.wilson@deliverfast.com",
            "phone": "+1-555-0103",
            "company": "DeliverFast LLC",
            "purpose": "delivery",
            "host_name": "Lisa Chen",
            "host_department": "Operations",
            "expected_date": "2026-03-02",
            "status": "checked_out",
            "check_in_time": datetime(2026, 3, 2, 10, 0, tzinfo=timezone.utc),
            "check_out_time": datetime(2026, 3, 2, 10, 45, tzinfo=timezone.utc),
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 3,
        },
        {
            "visitor_id": "VIS-20260302-0002",
            "name": "Maria Garcia",
            "email": "m.garcia@fixitpro.com",
            "phone": "+1-555-0104",
            "company": "FixIt Pro Services",
            "purpose": "maintenance",
            "host_name": "David Park",
            "host_department": "Facilities",
            "expected_date": "2026-03-02",
            "status": "cancelled",
            "check_in_time": None,
            "check_out_time": None,
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk Receptionist",
            "version": 2,
        },
        {
            "visitor_id": "VIS-20260303-0001",
            "name": "James Taylor",
            "email": "james.t@consultgroup.com",
            "phone": "+1-555-0105",
            "company": "Consult Group",
            "purpose": "meeting",
            "host_name": "Sarah Johnson",
            "host_department": "Engineering",
            "expected_date": "2026-03-03",
            "status": "pre_registered",
            "check_in_time": None,
            "check_out_time": None,
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 1,
        },
    ]

    for visitor in visitors:
        existing = await db.visitors.find_one(
            {"visitor_id": visitor["visitor_id"]}
        )
        if existing:
            print(f"  Visitor '{visitor['visitor_id']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        visitor["created_at"] = now
        visitor["updated_at"] = now
        await db.visitors.insert_one(visitor)
        print(f"  Created visitor: {visitor['visitor_id']} — {visitor['name']}")

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Visitors: {await db.visitors.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
