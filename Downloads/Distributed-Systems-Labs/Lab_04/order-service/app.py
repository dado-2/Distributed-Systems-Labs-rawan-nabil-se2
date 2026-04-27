from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

orders = []

PRODUCT_SERVICE_URL = "http://product-service:5000"

@app.route('/')
def home():
    return "Order Service is running"

@app.route('/orders', methods=['GET'])
def get_orders():
    return jsonify(orders)

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)

    # Validate product exists
    try:
        response = requests.get(f"{PRODUCT_SERVICE_URL}/products/{product_id}")
        if response.status_code != 200:
            return jsonify({"error": "Product not found"}), 404
        product = response.json()
    except requests.exceptions.RequestException:
        return jsonify({"error": "Unable to connect to product service"}), 500

    order = {
        "id": len(orders) + 1,
        "product_id": product_id,
        "product_name": product['name'],
        "quantity": quantity,
        "total_price": product['price'] * quantity
    }
    orders.append(order)
    return jsonify(order), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
