"""
app.py
======
Flask demo showing all HTTP methods: GET, POST, PUT, PATCH, DELETE.
Data is stored in-memory (no database needed).

Run:
    pip install flask
    python app.py

Then test with:
    curl, httpie, Postman, or the built-in test client (test_app.py)
"""

from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# ─────────────────────────────────────────────
# IN-MEMORY "DATABASE"
# ─────────────────────────────────────────────

products = {
    1: {"id": 1, "name": "Laptop",     "price": 25000, "in_stock": True},
    2: {"id": 2, "name": "Mouse",      "price":   499, "in_stock": True},
    3: {"id": 3, "name": "Keyboard",   "price":  1299, "in_stock": False},
}

next_id = 4   # simple auto-increment counter


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def product_or_404(product_id):
    """Return product dict, or abort with 404 if not found."""
    product = products.get(product_id)
    if product is None:
        abort(404, description=f"Product with id={product_id} not found.")
    return product


# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

# ── GET /products ────────────────────────────
# Returns all products.
# Optional query param: ?in_stock=true/false
@app.get("/products")
def get_all_products():
    """
    GET /products
    GET /products?in_stock=true

    Returns a list of all products.
    Use ?in_stock=true or ?in_stock=false to filter.
    """
    in_stock_filter = request.args.get("in_stock")

    result = list(products.values())

    if in_stock_filter is not None:
        wanted = in_stock_filter.lower() == "true"
        result = [p for p in result if p["in_stock"] == wanted]

    return jsonify({
        "count": len(result),
        "products": result
    }), 200


# ── GET /products/<id> ───────────────────────
# Returns a single product by id.
@app.get("/products/<int:product_id>")
def get_product(product_id):
    """
    GET /products/1

    Returns a single product by its id.
    404 if not found.
    """
    product = product_or_404(product_id)
    return jsonify(product), 200


# ── POST /products ───────────────────────────
# Creates a new product.
@app.post("/products")
def create_product():
    """
    POST /products
    Body (JSON): { "name": "Monitor", "price": 7500, "in_stock": true }

    Creates a new product. Returns 201 Created with the new product.
    """
    global next_id

    data = request.get_json()

    # Validate required fields
    if not data:
        abort(400, description="Request body must be JSON.")
    missing = [f for f in ("name", "price") if f not in data]
    if missing:
        abort(400, description=f"Missing required fields: {missing}")

    new_product = {
        "id":       next_id,
        "name":     data["name"],
        "price":    data["price"],
        "in_stock": data.get("in_stock", True),   # default True
    }
    products[next_id] = new_product
    next_id += 1

    return jsonify(new_product), 201


# ── PUT /products/<id> ───────────────────────
# Replaces an entire product (all fields required).
@app.put("/products/<int:product_id>")
def replace_product(product_id):
    """
    PUT /products/1
    Body (JSON): { "name": "Laptop Pro", "price": 35000, "in_stock": true }

    Replaces ALL fields of a product.
    Use PATCH if you only want to update some fields.
    404 if not found.
    """
    product_or_404(product_id)

    data = request.get_json()
    if not data:
        abort(400, description="Request body must be JSON.")
    missing = [f for f in ("name", "price", "in_stock") if f not in data]
    if missing:
        abort(400, description=f"Missing required fields for full replace: {missing}")

    updated = {
        "id":       product_id,
        "name":     data["name"],
        "price":    data["price"],
        "in_stock": data["in_stock"],
    }
    products[product_id] = updated

    return jsonify(updated), 200


# ── PATCH /products/<id> ─────────────────────
# Updates only the provided fields.
@app.patch("/products/<int:product_id>")
def update_product(product_id):
    """
    PATCH /products/1
    Body (JSON): { "price": 22000 }

    Updates only the fields you send.
    Perfect for toggling in_stock or changing just the price.
    404 if not found.
    """
    product = product_or_404(product_id)

    data = request.get_json()
    if not data:
        abort(400, description="Request body must be JSON.")

    allowed_fields = {"name", "price", "in_stock"}
    for key, value in data.items():
        if key in allowed_fields:
            product[key] = value

    return jsonify(product), 200


# ── DELETE /products/<id> ────────────────────
# Deletes a product.
@app.delete("/products/<int:product_id>")
def delete_product(product_id):
    """
    DELETE /products/1

    Deletes a product by id.
    Returns 204 No Content on success.
    404 if not found.
    """
    product_or_404(product_id)
    del products[product_id]
    return "", 204


# ─────────────────────────────────────────────
# ERROR HANDLERS
# ─────────────────────────────────────────────

@app.errorhandler(400)
def bad_request(e):
    return jsonify({"error": "Bad Request", "message": str(e.description)}), 400

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not Found", "message": str(e.description)}), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({"error": "Method Not Allowed"}), 405


# ─────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("Starting http-methods-demo on http://127.0.0.1:5000")
    print("See README.md for example curl commands.")
    app.run(debug=True)
