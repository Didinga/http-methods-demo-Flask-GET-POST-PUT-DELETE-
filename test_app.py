"""
test_app.py
===========
Tests for all HTTP methods using Flask's built-in test client.
No server needs to be running — just:

    pip install flask
    python test_app.py
"""

import json
import sys
from app import app, products, next_id


# ─────────────────────────────────────────────
# TEST SETUP
# ─────────────────────────────────────────────

def reset_state():
    """Reset in-memory data to a clean starting state before each test."""
    global next_id
    products.clear()
    products.update({
        1: {"id": 1, "name": "Laptop",   "price": 25000, "in_stock": True},
        2: {"id": 2, "name": "Mouse",    "price":   499, "in_stock": True},
        3: {"id": 3, "name": "Keyboard", "price":  1299, "in_stock": False},
    })
    import app as app_module
    app_module.next_id = 4


client = app.test_client()

passed = 0
failed = 0


def test(name, condition, detail=""):
    global passed, failed
    if condition:
        print(f"  ✅  {name}")
        passed += 1
    else:
        print(f"  ❌  {name}" + (f" → {detail}" if detail else ""))
        failed += 1


# ─────────────────────────────────────────────
# GET /products
# ─────────────────────────────────────────────

print("\n── GET /products ──────────────────────────")
reset_state()

res = client.get("/products")
data = res.get_json()
test("returns 200",           res.status_code == 200)
test("count equals 3",        data["count"] == 3)
test("products is a list",    isinstance(data["products"], list))

res = client.get("/products?in_stock=true")
data = res.get_json()
test("filter in_stock=true → 2 items",  data["count"] == 2)

res = client.get("/products?in_stock=false")
data = res.get_json()
test("filter in_stock=false → 1 item",  data["count"] == 1)


# ─────────────────────────────────────────────
# GET /products/<id>
# ─────────────────────────────────────────────

print("\n── GET /products/<id> ─────────────────────")
reset_state()

res = client.get("/products/1")
data = res.get_json()
test("returns 200",           res.status_code == 200)
test("correct product name",  data["name"] == "Laptop")

res = client.get("/products/999")
test("missing id → 404",      res.status_code == 404)


# ─────────────────────────────────────────────
# POST /products
# ─────────────────────────────────────────────

print("\n── POST /products ─────────────────────────")
reset_state()

new = {"name": "Monitor", "price": 7500, "in_stock": True}
res = client.post("/products",
                  data=json.dumps(new),
                  content_type="application/json")
data = res.get_json()
test("returns 201",           res.status_code == 201)
test("id assigned",           "id" in data)
test("name correct",          data["name"] == "Monitor")

# missing required field
res = client.post("/products",
                  data=json.dumps({"name": "Tablet"}),
                  content_type="application/json")
test("missing price → 400",   res.status_code == 400)

# no body (Flask returns 415 Unsupported Media Type when Content-Type is missing)
res = client.post("/products")
test("no body → 400 or 415",  res.status_code in (400, 415))


# ─────────────────────────────────────────────
# PUT /products/<id>
# ─────────────────────────────────────────────

print("\n── PUT /products/<id> ─────────────────────")
reset_state()

full = {"name": "Laptop Pro", "price": 35000, "in_stock": True}
res = client.put("/products/1",
                 data=json.dumps(full),
                 content_type="application/json")
data = res.get_json()
test("returns 200",              res.status_code == 200)
test("name updated",             data["name"] == "Laptop Pro")
test("price updated",            data["price"] == 35000)

# missing field for full replace
partial = {"name": "Laptop Pro", "price": 35000}
res = client.put("/products/1",
                 data=json.dumps(partial),
                 content_type="application/json")
test("partial body → 400",       res.status_code == 400)

res = client.put("/products/999",
                 data=json.dumps(full),
                 content_type="application/json")
test("missing id → 404",         res.status_code == 404)


# ─────────────────────────────────────────────
# PATCH /products/<id>
# ─────────────────────────────────────────────

print("\n── PATCH /products/<id> ───────────────────")
reset_state()

res = client.patch("/products/2",
                   data=json.dumps({"price": 299}),
                   content_type="application/json")
data = res.get_json()
test("returns 200",              res.status_code == 200)
test("price updated",            data["price"] == 299)
test("name unchanged",           data["name"] == "Mouse")

res = client.patch("/products/3",
                   data=json.dumps({"in_stock": True}),
                   content_type="application/json")
data = res.get_json()
test("toggle in_stock",          data["in_stock"] is True)

res = client.patch("/products/999",
                   data=json.dumps({"price": 1}),
                   content_type="application/json")
test("missing id → 404",         res.status_code == 404)


# ─────────────────────────────────────────────
# DELETE /products/<id>
# ─────────────────────────────────────────────

print("\n── DELETE /products/<id> ──────────────────")
reset_state()

res = client.delete("/products/1")
test("returns 204",              res.status_code == 204)
test("empty body",               res.data == b"")

res = client.get("/products/1")
test("product gone after delete", res.status_code == 404)

res = client.delete("/products/999")
test("missing id → 404",         res.status_code == 404)


# ─────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────

total = passed + failed
print(f"\n{'─' * 45}")
print(f"  Results: {passed}/{total} passed", end="")
if failed:
    print(f"  ({failed} failed) ❌")
    sys.exit(1)
else:
    print("  — all good! ✅")
