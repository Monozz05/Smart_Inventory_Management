from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory user store (replace with database in production)
users = {}

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'message': 'Email and password required'}), 400
    if email in users:
        return jsonify({'message': 'User already exists'}), 400
    users[email] = password
    return jsonify({'message': 'Registration successful'}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'message': 'Email and password required'}), 400
    if users.get(email) != password:
        return jsonify({'message': 'Invalid credentials'}), 401
    # In a real app, return a JWT or session token here
    return jsonify({'message': 'Login successful', 'user': {'email': email}, 'token': 'demo-token'}), 200

if __name__ == '__main__':
    app.run(debug=True)
