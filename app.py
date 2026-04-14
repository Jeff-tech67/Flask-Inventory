from flask import Flask, request, jsonify
import requests

# Mock database: array of inventory items
inventory = [
    {
        'id': 1,
        'product_name': 'Organic Almond Milk',
        'brands': 'Silk',
        'ingredients_text': 'Filtered water, almonds, cane sugar, sea salt, carrageenan, vitamin D2, vitamin E.',
        'price': 3.99,
        'stock': 50
    },
    {
        'id': 2,
        'product_name': 'Whole Wheat Bread',
        'brands': 'Wonder',
        'ingredients_text': 'Whole wheat flour, water, yeast, salt, sugar.',
        'price': 2.49,
        'stock': 30
    },
    {
        'id': 3,
        'product_name': 'Cheddar Cheese',
        'brands': 'Kraft',
        'ingredients_text': 'Milk, cheese cultures, salt, enzymes.',
        'price': 4.99,
        'stock': 20
    }
]

app = Flask(__name__)

@app.route('/inventory', methods=['GET'])
def get_inventory():
    """Fetch all inventory items."""
    return jsonify(inventory)

@app.route('/inventory/<int:id>', methods=['GET'])
def get_item(id):
    """Fetch a single inventory item by ID."""
    item = next((i for i in inventory if i['id'] == id), None)
    if item:
        return jsonify(item)
    return jsonify({'error': 'Item not found'}), 404

@app.route('/inventory', methods=['POST'])
def add_item():
    """Add a new inventory item."""
    data = request.get_json()
    if not data or 'product_name' not in data:
        return jsonify({'error': 'Invalid data, product_name required'}), 400
    new_id = max(i['id'] for i in inventory) + 1 if inventory else 1
    item = {
        'id': new_id,
        'product_name': data.get('product_name'),
        'brands': data.get('brands', ''),
        'ingredients_text': data.get('ingredients_text', ''),
        'price': data.get('price', 0.0),
        'stock': data.get('stock', 0)
    }
    inventory.append(item)
    return jsonify(item), 201

@app.route('/inventory/<int:id>', methods=['PATCH'])
def update_item(id):
    """Update an existing inventory item."""
    item = next((i for i in inventory if i['id'] == id), None)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Invalid data'}), 400
    item.update(data)
    return jsonify(item)

@app.route('/inventory/<int:id>', methods=['DELETE'])
def delete_item(id):
    """Delete an inventory item by ID."""
    global inventory
    item = next((i for i in inventory if i['id'] == id), None)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    inventory = [i for i in inventory if i['id'] != id]
    return jsonify({'message': 'Item deleted'})

@app.route('/fetch/<barcode>', methods=['GET'])
def fetch_item(barcode):
    """Fetch product details from OpenFoodFacts API by barcode."""
    product = fetch_product(barcode)
    if product:
        return jsonify(product)
    return jsonify({'error': 'Product not found'}), 404

def fetch_product(barcode):
    """Helper function to fetch product from OpenFoodFacts API."""
    url = f'https://world.openfoodfacts.org/api/v0/product/{barcode}.json'
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 1:
                product = data['product']
                return {
                    'product_name': product.get('product_name', ''),
                    'brands': product.get('brands', ''),
                    'ingredients_text': product.get('ingredients_text', '')
                }
    except requests.RequestException:
        pass
    return None

if __name__ == '__main__':
    app.run(debug=True)