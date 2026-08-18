import pytest
from models.product import Product, ProductVariant, Inventory

@pytest.mark.asyncio
async def test_checkout_empty_cart(test_client, auth_headers):
    response = await test_client.post("/api/v1/orders/checkout", headers=auth_headers)
    assert response.status_code == 400

@pytest.mark.asyncio
async def test_checkout_success(test_client, auth_headers, db_session):
    p = Product(name="P", description="D", brand="B", category="C", subcategory="S", gender="M", material="M", base_price=10.0)
    db_session.add(p)
    await db_session.flush()
    
    v = ProductVariant(product_id=p.id, sku="SKU2", color="C", size="S", price=10.0)
    db_session.add(v)
    await db_session.flush()
    
    inv = Inventory(variant_id=v.id, quantity=10, reserved_quantity=0)
    db_session.add(inv)
    await db_session.commit()
    
    # Add to cart
    await test_client.post("/api/v1/cart/items", json={"variant_id": str(v.id), "quantity": 1}, headers=auth_headers)
    
    # Checkout
    response = await test_client.post("/api/v1/orders/checkout", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "CONFIRMED"
    assert data["total_amount"] == 10.0
