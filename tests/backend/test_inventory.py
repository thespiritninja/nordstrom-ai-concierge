import pytest
import uuid
from models.product import Product, ProductVariant, Inventory


async def _create_product_with_inventory(db_session, quantity: int, reserved: int = 0) -> tuple[ProductVariant, Inventory]:
    product = Product(
        name="Inventory Test Product",
        description="Desc",
        brand="TestBrand",
        category="Women",
        subcategory="Tops",
        gender="F",
        material="Cotton",
        base_price=50.0,
        rating=4.0,
    )
    db_session.add(product)
    await db_session.flush()

    variant = ProductVariant(
        product_id=product.id,
        sku=f"SKU-{uuid.uuid4().hex[:8]}",
        color="Black",
        size="M",
        price=50.0,
    )
    db_session.add(variant)
    await db_session.flush()

    inventory = Inventory(
        variant_id=variant.id,
        quantity=quantity,
        reserved_quantity=reserved,
    )
    db_session.add(inventory)
    await db_session.commit()
    await db_session.refresh(variant)
    return variant, inventory


@pytest.mark.asyncio
async def test_get_inventory_available_quantity(test_client, db_session):
    variant, _ = await _create_product_with_inventory(db_session, quantity=10, reserved=3)

    response = await test_client.get(f"/api/v1/inventory/{variant.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["quantity_available"] == 7


@pytest.mark.asyncio
async def test_get_inventory_fully_reserved(test_client, db_session):
    variant, _ = await _create_product_with_inventory(db_session, quantity=5, reserved=5)

    response = await test_client.get(f"/api/v1/inventory/{variant.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["quantity_available"] == 0


@pytest.mark.asyncio
async def test_get_inventory_nonexistent_variant(test_client):
    fake_id = uuid.uuid4()
    response = await test_client.get(f"/api/v1/inventory/{fake_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_cart_add_enforces_inventory_limit(test_client, db_session, test_customer, auth_headers):
    variant, _ = await _create_product_with_inventory(db_session, quantity=2, reserved=0)

    # Adding quantity within limit succeeds
    response = await test_client.post(
        "/api/v1/cart/items",
        json={"variant_id": str(variant.id), "quantity": 2},
        headers=auth_headers,
    )
    assert response.status_code == 200

    # Adding over available stock is rejected
    response = await test_client.post(
        "/api/v1/cart/items",
        json={"variant_id": str(variant.id), "quantity": 10},
        headers=auth_headers,
    )
    assert response.status_code in (400, 409, 422)
