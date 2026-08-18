import pytest

@pytest.mark.asyncio
async def test_register(test_client):
    response = await test_client.post("/api/v1/auth/register", json={
        "email": "newuser@example.com",
        "password": "password123",
        "first_name": "New",
        "last_name": "User"
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data

@pytest.mark.asyncio
async def test_login(test_client, test_customer):
    response = await test_client.post("/api/v1/auth/login", json={
        "email": test_customer.email,
        "password": "password123"
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data

@pytest.mark.asyncio
async def test_protected_route_rejection(test_client):
    response = await test_client.get("/api/v1/customers/me")
    assert response.status_code == 401
