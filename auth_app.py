from flask import Flask, request, jsonify, render_template_string
import hashlib
import jwt
import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'my_super_secret_key_123'

# Simulated Database in Memory
users_db = {}

def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

# Simple HTML Frontend for Login/Signup
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head><title>Secure Auth</title><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="font-family: Arial; margin: 30px; background: #f4f7f6; text-align: center;">
    <h2>🔐 Secure Authentication System</h2>
    <div style="background: white; padding: 20px; display: inline-block; border-radius: 8px; box-shadow: 0px 0px 10px #ccc; margin-top: 20px;">
        <h3>Register / Login</h3>
        <input type="text" id="username" placeholder="Username" style="padding: 10px; width: 80%; margin-bottom: 10px;"><br>
        <input type="password" id="password" placeholder="Password" style="padding: 10px; width: 80%; margin-bottom: 15px;"><br>
        <button onclick="handleAuth('/register')" style="padding: 10px 20px; background: #28a745; color: white; border: none; cursor: pointer; margin-right: 5px;">Sign Up</button>
        <button onclick="handleAuth('/login')" style="padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer;">Log In</button>
    </div>
    <h4 id="response" style="margin-top: 20px; color: #333; word-break: break-all; max-width: 400px; margin-left: auto; margin-right: auto;"></h4>

    <script>
        function handleAuth(endpoint) {
            var user = document.getElementById("username").value;
            var pass = document.getElementById("password").value;
            if(!user || !pass) { alert("Please fill all fields"); return; }
            
            fetch(window.location.origin + endpoint, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({username: user, password: pass})
            })
            .then(res => res.json())
            .then(data => {
                var respEl = document.getElementById("response");
                if(data.token) {
                    respEl.innerHTML = "<span style='color:green'><b>Login Successful! ✔️</b><br><br><span style='font-size:12px; color:#555;'>JWT Token:</span><br>" + data.token + "</span>";
                } else if(data.message) {
                    respEl.innerHTML = "<span style='color:green'>" + data.message + "</span>";
                } else {
                    respEl.innerHTML = "<span style='color:red'>" + (data.error || "Error") + "</span>";
                }
            })
            .catch(err => {
                document.getElementById("response").innerHTML = "<span style='color:red'>Request Failed: " + err + "</span>";
            });
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username in users_db:
        return jsonify({"error": "User already exists!"}), 400

    users_db[username] = hash_password(password)
    return jsonify({"message": "User registered successfully! Now click Log In."}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    user_hash = users_db.get(username)
    if user_hash and user_hash == hash_password(password):
        token = jwt.encode({
            'user': username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }, app.config['SECRET_KEY'], algorithm='HS256')
        
        return jsonify({"token": token}), 200
    
    return jsonify({"error": "Invalid username or password!"}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)

