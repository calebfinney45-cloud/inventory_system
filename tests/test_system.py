import pytest
from unittest.mock import patch
from app import app
from models import inventory_db, InventoryItem

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        # Clear database context before running a clean test operation
        inventory_db.clear()
        yield client

def test_api_get_empty_inventory(client):
    """Verifies inventory route reads empty array."""
    res = client.get("/inventory")
    assert res.status_code == 200
    assert res.get_json() == []

@patch("app.fetch_product_by_barcode")
def test_api_post_create_item(mock_fetch, client):
    """Verifies product item gets appended with mocked API injection details."""
    mock_fetch.return_value = {
        "product_name": "Mock Milk",
        "brands": "Mock Brand",
        "ingredients_text": "Water, Almonds"
    }
    
    payload = {"barcode": "111111", "price": 2.50, "stock": 10}
    res = client.post("/inventory", json=payload)
    
    assert res.status_code == 201
    data = res.get_json()
    assert data["id"] == 1
    assert data["product_details"]["product_name"] == "Mock Milk"

def test_api_patch_update_item(client):
    """Verifies patch endpoints change system state records correctly."""
    item = InventoryItem(1, "111111", 2.50, 10)
    inventory_db.append(item)
    
    res = client.patch("/inventory/1", json={"price": 3.00, "stock": 15})
    assert res.status_code == 200
    assert inventory_db[0].price == 3.00
    assert inventory_db[0].stock == 15

def test_api_delete_item(client):
    """Verifies item removal execution loops clear records."""
    item = InventoryItem(1, "111111", 2.50, 10)
    inventory_db.append(item)
    
    res = client.delete("/inventory/1")
    assert res.status_code == 204
    assert len(inventory_db) == 0