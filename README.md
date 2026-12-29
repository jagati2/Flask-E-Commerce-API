# Flask e-commerce API

A REST API for products and a shopping cart, built with Python, Flask and MySQL.

## Endpoints

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/products` | List all products |
| GET | `/products/<id>` | Get one product |
| POST | `/products` | Add a product |
| PUT | `/products/<id>` | Update a product |
| DELETE | `/products/<id>` | Delete a product |
| GET | `/cart` | List cart items |
| GET | `/cart/<id>` | Get one cart item |
| POST | `/cart` | Add a product to the cart |
| PUT | `/cart/<id>` | Update a cart item |
| DELETE | `/cart/<id>` | Remove a cart item |
| GET | `/health` | Check that the API is running |

Send and receive JSON. Errors come back as `{"error": "..."}` with a matching status code.

## Run it

You need Python 3.10 or later and MySQL 8.

1. Install the packages:

   ```
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. In MySQL, create the database and a user for the API:

   ```sql
   CREATE DATABASE flask_ecommerce;
   CREATE USER 'shop'@'localhost' IDENTIFIED BY 'choose-a-password';
   GRANT ALL PRIVILEGES ON flask_ecommerce.* TO 'shop'@'localhost';
   USE flask_ecommerce;
   SOURCE schema.sql;
   ```

3. Copy `.env.example` to `.env` and put your database password in it. Git ignores `.env`, so the password stays on your machine.

4. Start the API with `flask run`.

## Try it

```
curl -X POST http://localhost:5000/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Mug", "description": "Blue mug", "price": 12.50}'

curl http://localhost:5000/products
```

## Project layout

- `controllers/`: routes and input checks
- `models/`: database queries
- `db.py`: database connection, configured by environment variables
- `schema.sql`: table definitions
- `tests/`: API tests, which run against a real MySQL database

## Run the tests

The tests empty both tables, so set `DB_NAME` to a separate test database first.

```
pip install -r requirements-dev.txt
python -m pytest
```

GitHub Actions runs the same tests on every push.

## What I would change next

- Reuse database connections with a connection pool.
- Add user accounts, so each user has their own cart.
- Add paging to the product list.
