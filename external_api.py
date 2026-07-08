import requests

def fetch_product_by_barcode(barcode):
    """
    Queries the OpenFoodFacts API to fetch product details using a barcode string.
    Returns a dictionary of relevant details if found, or an empty dict if not.
    """
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        # Send a GET requestto the external API
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()

            #OpenFoodFacts API returns status = 1 if product is found
            if data.get("status") == 1:
                product_data = data.get("product", {})

                # Extract and return only structured fields/ necessary/ ones we want
                return {
                    "product_name": product_data.get("product_name", "Unknown Product"),
                    "brands": product_data.get("brands", "Unknown Brand"),
                    "ingredients_text": product_data.get("ingredients_text", "Ingredients not available")
                }
    except requests.RequestException:
        # Catch network timeouts or connection drops safely
        pass

    return {}