import pytest
from httpx import AsyncClient, ASGITransport
from main import app

# We use a fixture so the transport is managed cleanly
@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

@pytest.mark.asyncio
async def test_create_expense(client):
    payload = {"title": "Test Coffee", "amount": 4.5, "category": "Food"}
    response = await client.post("/expenses/", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Test Coffee"

@pytest.mark.asyncio
async def test_get_expenses(client):
    response = await client.get("/expenses/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_delete_expense_not_found(client):
    fake_id = "507f1f77bcf86cd799439011"
    response = await client.delete(f"/expenses/{fake_id}")
    assert response.status_code in [200, 404]