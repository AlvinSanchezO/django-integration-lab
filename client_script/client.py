import requests
import json

# API Base URL - Ensure Django is running at this address
BASE_URL = "http://127.0.0.1:8000/api/products/"

def get_products(label="GET ALL PRODUCTS"):
    """Step 1 & 5: Reading Data (GET)"""
    print(f"\n--- {label} ---")
    try:
        response = requests.get(BASE_URL, timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=4)}")
        return response.json()
    except requests.exceptions.ConnectionError:
        print("Error: Server is down!")
        return []

def create_product():
    """Step 2: Creating Records (POST)"""
    print("\n--- 2. POST: CREATING A NEW PRODUCT ---")
    new_data = {
        "name": "Gaming Mouse",
        "description": "Wireless RGB mouse",
        "price": 45.50,
        "stock": 25
    }
    # json= parameter handles serialization and Content-Type header
    response = requests.post(BASE_URL, json=new_data)
    print(f"Status Code: {response.status_code} (Created)")
    return response.json()

def update_product(product_id):
    """Step 3: Update (PATCH)"""
    print(f"\n--- 3. PATCH: UPDATING PRODUCT ID {product_id} ---")
    update_url = f"{BASE_URL}{product_id}/"
    patch_data = {"price": 39.99}
    response = requests.patch(update_url, json=patch_data)
    print(f"Status Code: {response.status_code} (Updated)")

def delete_product(product_id):
    """Step 4: Deletion (DELETE)"""
    print(f"\n--- 4. DELETE: REMOVING PRODUCT ID {product_id} ---")
    delete_url = f"{BASE_URL}{product_id}/"
    response = requests.delete(delete_url)
    print(f"Status Code: {response.status_code} (No Content)")

if __name__ == "__main__":
    # Full CRUD Cycle
    get_products("INITIAL STATE")
    
    product = create_product()
    p_id = product.get('id')
    
    if p_id:
        update_product(p_id)
        get_products("STATE AFTER UPDATE")
        delete_product(p_id)
        get_products("FINAL STATE")