import pytest
from models.product import Product

@pytest.mark.asyncio
async def test_search_products_empty(test_client):
    response = await test_client.get("/api/v1/products/search")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 0
    assert data["items"] == []

@pytest.mark.asyncio
async def test_search_products_with_data(test_client, db_session):
    p = Product(name="Test Product", description="Desc", brand="Brand", category="Cat", subcategory="Subcat", gender="M", material="Cotton", base_price=10.0, rating=4.5)
    db_session.add(p)
    await db_session.commit()
    
    response = await test_client.get("/api/v1/products/search")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1
    assert data["items"][0]["name"] == "Test Product"
