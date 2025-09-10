from flask import Flask, request, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUEST_COUNT = Counter('order_service_requests_total', 'Total requests to order service')
orders_db = []

@app.route('/orders', methods=['POST'])
def place_order():
    REQUEST_COUNT.inc()
    data = request.json
    orders_db.append(data)
    return jsonify({"message": "Order placed"}), 201

@app.route('/orders', methods=['GET'])
def get_orders():
    REQUEST_COUNT.inc()
    return jsonify(orders_db)

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)

