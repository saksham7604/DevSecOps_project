from flask import Flask,jsonify

app = Flask(__name__)

products = [
    {"id":1,"name":"Laptop","price":999},
    {"id":2,"name":"Headphone","price":99},
    {"id":3,"name":"Keyboard","price":49}
]

@app.route("/products")
def get_products():
    return jsonify(products)

@app.route("/")
def home():
    return "Backend Running"

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000)