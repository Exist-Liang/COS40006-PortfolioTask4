from flask import Flask, jsonify, request

app = Flask(__name__)

@app.get("/")
def home():
    return "Hello, Docker Flask!"

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.get("/echo")
def echo():
    msg = request.args.get("msg", "hello")
    return jsonify({"echo": msg})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)