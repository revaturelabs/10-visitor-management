import pytest
import time

_ts = str(int(time.time()))


@pytest.mark.asyncio
async def test_register_visitor_success(client, admin_headers):
    payload = {
        "name": "Test Visitor",
        "email": f"visitor_{_ts}@example.com",
        "phone": "+1-555-1234",
        "company": "Example Inc",
        "purpose": "meeting",
        "host_name": "Jane Doe",
        "host_department": "Sales",
        "expected_date": "2026-03-15",
    }
    response = await client.post(
        "/api/v1/visitors", json=payload, headers=admin_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "visitor_id" in data["data"]
    assert data["data"]["status"] == "pre_registered"


@pytest.mark.asyncio
async def test_register_visitor_receptionist_success(client, receptionist_headers):
    payload = {
        "name": "Another Visitor",
        "email": f"another_{_ts}@example.com",
        "phone": "+1-555-5678",
        "company": "Another Corp",
        "purpose": "interview",
        "host_name": "John Smith",
        "host_department": "HR",
        "expected_date": "2026-03-16",
    }
    response = await client.post(
        "/api/v1/visitors", json=payload, headers=receptionist_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_register_visitor_security_forbidden(client, security_headers):
    payload = {
        "name": "Blocked Visitor",
        "email": f"blocked_{_ts}@example.com",
        "phone": "+1-555-0000",
        "company": "Blocked Corp",
        "purpose": "delivery",
        "host_name": "Nobody",
        "host_department": "None",
        "expected_date": "2026-03-17",
    }
    response = await client.post(
        "/api/v1/visitors", json=payload, headers=security_headers
    )
    assert response.status_code == 403
    data = response.json()
    assert data["success"] is False


@pytest.mark.asyncio
async def test_register_visitor_missing_name(client, admin_headers):
    payload = {
        "email": f"noname_{_ts}@example.com",
        "phone": "+1-555-0000",
        "company": "Corp",
        "purpose": "meeting",
        "host_name": "Host",
        "host_department": "Dept",
        "expected_date": "2026-03-15",
    }
    response = await client.post(
        "/api/v1/visitors", json=payload, headers=admin_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_list_visitors_success(client, admin_headers):
    response = await client.get("/api/v1/visitors", headers=admin_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_visitors_with_filter(client, admin_headers):
    response = await client.get(
        "/api/v1/visitors?status=pre_registered", headers=admin_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_list_visitors_security_can_view(client, security_headers):
    response = await client.get("/api/v1/visitors", headers=security_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_visitor_not_found(client, admin_headers):
    response = await client.get(
        "/api/v1/visitors/000000000000000000000000", headers=admin_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_visitor_success(client, admin_headers, sample_visitor):
    visitor_id = str(sample_visitor["_id"])
    response = await client.get(
        f"/api/v1/visitors/{visitor_id}", headers=admin_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["visitor_id"] == sample_visitor["visitor_id"]


@pytest.mark.asyncio
async def test_stub_check_in_returns_501(client, admin_headers):
    response = await client.post(
        "/api/v1/visitors/fakeid/check-in", headers=admin_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_stub_check_out_returns_501(client, admin_headers):
    response = await client.post(
        "/api/v1/visitors/fakeid/check-out", headers=admin_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/visitors")
    assert response.status_code in [403, 422]
