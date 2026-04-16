# 🌐 HTTP Methods Demo — Flask + Products API

A focused Flask project demonstrating all core HTTP methods: **GET, POST, PUT, PATCH, DELETE** — with a products API as the example domain.

## 📌 What this covers

| Method   | Endpoint              | What it does                        |
|----------|-----------------------|-------------------------------------|
| `GET`    | `/products`           | List all products (with filtering)  |
| `GET`    | `/products/<id>`      | Get one product by id               |
| `POST`   | `/products`           | Create a new product                |
| `PUT`    | `/products/<id>`      | Replace a product (all fields)      |
| `PATCH`  | `/products/<id>`      | Update specific fields only         |
| `DELETE` | `/products/<id>`      | Delete a product                    |

Data is stored **in-memory** — no database setup needed.

## ▶️ Quick start

```bash
git clone https://github.com/Didinga/http-methods-demo.git
cd http-methods-demo
pip install flask
python app.py
```

Server runs at `http://127.0.0.1:5000`

## 🧪 Run tests

```bash
python test_app.py
```

Uses Flask's built-in test client — no server needs to be running.

## 📂 Project structure

```
http-methods-demo/
├── app.py          # Flask app with all routes
├── test_app.py     # Tests for every endpoint
└── README.md
```

## 🔧 Example curl commands

### GET — list all products
```bash
curl http://localhost:5000/products
```

### GET — filter by stock status
```bash
curl "http://localhost:5000/products?in_stock=true"
```

### GET — single product
```bash
curl http://localhost:5000/products/1
```

### POST — create new product
```bash
curl -X POST http://localhost:5000/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Monitor", "price": 7500, "in_stock": true}'
```

### PUT — replace entire product (all fields required)
```bash
curl -X PUT http://localhost:5000/products/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop Pro", "price": 35000, "in_stock": true}'
```

### PATCH — update only specific fields
```bash
curl -X PATCH http://localhost:5000/products/1 \
  -H "Content-Type: application/json" \
  -d '{"price": 22000}'
```

### DELETE — remove a product
```bash
curl -X DELETE http://localhost:5000/products/2
```

## 💡 PUT vs PATCH — what's the difference?

| | `PUT` | `PATCH` |
|---|---|---|
| Sends | All fields | Only changed fields |
| Missing fields | Overwritten / error | Left unchanged |
| Use when | Replacing the whole resource | Small update |

```python
# PUT — you must send everything
{"name": "Laptop Pro", "price": 35000, "in_stock": true}

# PATCH — send only what changed
{"price": 22000}
```

## 📊 HTTP status codes used

| Code | Meaning | When |
|------|---------|------|
| `200` | OK | Successful GET, PUT, PATCH |
| `201` | Created | Successful POST |
| `204` | No Content | Successful DELETE |
| `400` | Bad Request | Missing/invalid fields |
| `404` | Not Found | Product id doesn't exist |
| `405` | Method Not Allowed | Wrong HTTP method for route |

## 🛠️ Tech

- Python 3.10+
- Flask 3.x
- No external database

## 👤 Author

[Didinga](https://github.com/Didinga)
