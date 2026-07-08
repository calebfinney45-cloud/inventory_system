from flask import Flask, jsonify, request
from models import inventory_db, InventoryItem

app = Flask(__name__)

# 1. GET /inventory - Fetch all items
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify([item.to_dict() for item in inventory_db]), 200

# 2. GET /inventory<id> - Fetch a single item
@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    for item in inventory_db:
        if item.id == item_id:
            return jsonify(item.to_dict()), 200
    return jsonify({"error": "Item nto found"}), 404

# 3. POST /inventory - Add a new item
@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json() or {}
    barcode = data.get("barcode")
    price = data.get("price")
    stock = data.get("stock")
    product_details = data.get("product-details", {})

    # Vaidation
    if not barcode or price is None or stock is None:
        return jsonify({"error": "Missing required fields (barcode, price, stock)"}),400
    
    # Generate unique ID
    new_id = inventory_db[-1].id + 1 if inventory_db else 1

    new_item = InventoryItem(new_id, barcode, price, stock, product_details)
    inventory_db.append(new_item)
    return jsonify(new_item.to_dict()), 201

# 4. PATCH /inventory/<id> - Update price/stock
@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    data = request.get_json() or {}

    for item in inventory_db:
        if item.id == item_id:
            if "price" in data:
                item.price = float(data["price"])
            if "stock" in data:
                item.stock = int(data["stock"]) 
            return jsonify(item.to_dict()), 200
        
    return jsonify({"error": "Item not found"}), 404

# 5. DELETE /inventory/<id> - Remove an item
@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    for item in inventory_db:
        if item.id == item_id:
            inventory_db.remove(item)
            return '', 204
    return jsonify({"error": "Item not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5555)