from flask import Flask, request, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUEST_COUNT = Counter('product_service_requests_total', 'Total requests to product service')
products_db = {}

@app.route('/products', methods=['POST'])
def add_product():
    REQUEST_COUNT.inc()
    data = request.json
    product_id = data.get('id')
    products_db[product_id] = {"name": data.get('name'), "price": data.get('price')}
    return jsonify({"message": "Product added"}), 201

@app.route('/products', methods=['GET'])
def get_products():
    REQUEST_COUNT.inc()
    return jsonify(products_db)

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5002, debug=True)

