import pytest
from models.product import Product, ProductVariant, Inventory

@pytest.mark.asyncio
async def test_get_cart_empty(test_client, auth_headers):
    response = await test_client.get("/api/v1/cart", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["items"] == []

@pytest.mark.asyncio
async def test_add_item_to_cart(test_client, auth_headers, db_session):
    p = Product(name="P", description="D", brand="B", category="C", subcategory="S", gender="M", material="M", base_price=10.0)
    db_session.add(p)
    await db_session.flush()
    
    v = ProductVariant(product_id=p.id, sku="SKU1", color="C", size="S", price=10.0)
    db_session.add(v)
    await db_session.flush()
    
    inv = Inventory(variant_id=v.id, quantity=10, reserved_quantity=0)
    db_session.add(inv)
    await db_session.commit()
    
    response = await test_client.post("/api/v1/cart/items", json={"variant_id": str(v.id), "quantity": 2}, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 1
    assert data["items"][0]["quantity"] == 2
