from flask import Flask, request, jsonify, Response
from werkzeug.security import generate_password_hash, check_password_hash
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUEST_COUNT = Counter('user_service_requests_total', 'Total requests to user service')
users_db = {}

@app.route('/signup', methods=['POST'])
def signup():
    REQUEST_COUNT.inc()
    data = request.json
    email = data.get('email')
    if email in users_db:
        return jsonify({"message": "User already exists"}), 400
    hashed_password = generate_password_hash(data.get('password'))
    users_db[email] = {"username": data.get('username'), "password": hashed_password}
    return jsonify({"message": "Signup successful"}), 201

@app.route('/login', methods=['POST'])
def login():
    REQUEST_COUNT.inc()
    data = request.json
    user = users_db.get(data.get('email'))
    if not user or not check_password_hash(user['password'], data.get('password')):
        return jsonify({"message": "Invalid email or password"}), 401
    return jsonify({"message": "Login successful"}), 200

@app.route('/users', methods=['GET'])
def get_users():
    REQUEST_COUNT.inc()
    return jsonify(list(users_db.keys()))

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5003, debug=True)

