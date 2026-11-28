import pytest
from schema.product_schema import ProductResponse
from utils.data_generator import generate_product_payload


def test_get_single_product_schema(api_client):
    response = api_client.get_product(1)
    assert response.status_code == 200

    # Validates all field names, types, and price > 0 constraint automatically
    product = ProductResponse(**response.json())
    assert product.id == 1


def test_create_update_delete_product_flow(api_client):
    # 1. CREATE (POST)
    payload = generate_product_payload()
    create_res = api_client.create_product(payload)
    assert create_res.status_code == 201

    created_data = ProductResponse(**create_res.json())
    assert created_data.title == payload["title"]
    assert created_data.price == payload["price"]

    # 2. UPDATE (PUT) - DummyJSON simulates updates on existing IDs (1-194)
    updated_payload = {"title": "Updated Mechanical Keyboard", "price": 149.99}
    update_res = api_client.update_product(1, updated_payload)
    assert update_res.status_code == 200
    assert update_res.json()["title"] == updated_payload["title"]

    # 3. DELETE
    delete_res = api_client.delete_product(1)
    assert delete_res.status_code == 200
    assert delete_res.json()["isDeleted"] is True


@pytest.mark.parametrize("invalid_id", [0, -5, 999999, "invalid_string"])
def test_get_nonexistent_product(api_client, invalid_id):
    response = api_client.get_product(invalid_id)
    assert response.status_code == 404
