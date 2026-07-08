import requests

API_URL = "http://127.0.0.1:5555/inventory"

def print_menu():
    print("\n=== INVENTORY MANAGEMENT ADMIN PORTAL ===")
    print("1. View Full Inventory")
    print("2. Add New Product (Auto-Enrich via Barcode)")
    print("3. Update Product Price/Stock")
    print("4. Delete Product from System")
    print("5. Exit")

def view_inventory():
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            items = response.json()
            if not items:
                print("\n[!] The inventory is currently empty.")
                return
            for item in items:
                details = item.get('product_details', {})
                name = details.get('product_name', 'N/A')
                brand = details.get('brands', 'N/A')
                print(f"\nID: {item['id']} | Barcode: {item['barcode']}")
                print(f"  Name: {name} ({brand})")
                print(f"  Price: ${item['price']:.2f} | Stock: {item['stock']} units")
    except requests.RequestException:
        print("[Error] Could not connect to Flask API server.")

def add_product():
    barcode = input("Enter product barcode: ").strip()
    try:
        price = float(input("Enter selling price: "))
        stock = int(input("Enter initial stock quantity: "))
    except ValueError:
        print("[Error] Invalid numerical input for price or stock.")
        return

    payload = {"barcode": barcode, "price": price, "stock": stock}
    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 201:
            print("\n[Success] Product added and enriched successfully!")
            print(response.json())
        else:
            print(f"\n[Fail] Server rejected request: {response.json().get('error')}")
    except requests.RequestException:
        print("[Error] Could not connect to Flask API server.")

def update_product():
    try:
        item_id = int(input("Enter the Product ID to update: "))
    except ValueError:
        print("[Error] ID must be an integer.")
        return

    print("Leave field blank if you do not wish to update it.")
    price_input = input("Enter new price: ").strip()
    stock_input = input("Enter new stock: ").strip()

    payload = {}
    if price_input:
        payload["price"] = float(price_input)
    if stock_input:
        payload["stock"] = int(stock_input)

    if not payload:
        print("No changes specified.")
        return

    try:
        response = requests.patch(f"{API_URL}/{item_id}", json=payload)
        if response.status_code == 200:
            print("\n[Success] Product updated successfully!")
        else:
            print(f"\n[Fail] {response.json().get('error')}")
    except requests.RequestException:
        print("[Error] Could not connect to Flask API server.")

def delete_product():
    try:
        item_id = int(input("Enter the Product ID to delete: "))
    except ValueError:
        print("[Error] ID must be an integer.")
        return

    try:
        response = requests.delete(f"{API_URL}/{item_id}")
        if response.status_code == 204:
            print("\n[Success] Product permanently removed from tracking.")
        else:
            print(f"\n[Fail] {response.json().get('error')}")
    except requests.RequestException:
        print("[Error] Could not connect to Flask API server.")

def main():
    while True:
        print_menu()
        choice = input("\nSelect an administrative action (1-5): ").strip()
        if choice == "1":
            view_inventory()
        elif choice == "2":
            add_product()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            print("\nExiting Admin Portal. Goodbye!")
            break
        else:
            print("[!] Invalid option selected. Please select a valid choice.")

if __name__ == "__main__":
    main()