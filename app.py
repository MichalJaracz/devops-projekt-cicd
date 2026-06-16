from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from AKS"

@app.route('/health')
def health_check():
    return jsonify({"status": "ok", "healthy": True}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)