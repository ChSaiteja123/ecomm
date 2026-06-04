# ShopHub REST API Documentation

Base URL: `http://127.0.0.1:8000/api/`  
Interactive docs: `http://127.0.0.1:8000/api/docs/`  
ReDoc: `http://127.0.0.1:8000/api/docs/redoc/`  
OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

---

## Authentication

The API uses **JWT (JSON Web Tokens)**.

### Flow
```
1. POST /api/auth/register/  →  receive { access, refresh }
   OR
   POST /api/auth/login/     →  receive { access, refresh }

2. Set header on every protected request:
   Authorization: Bearer <access_token>

3. When access token expires (60 min), refresh it:
   POST /api/auth/token/refresh/  →  receive new { access }

4. On logout:
   POST /api/auth/logout/  body: { "refresh": "<refresh_token>" }
```

---

## Endpoints

### ── AUTH ──────────────────────────────────────────────────────────────────

#### `POST /api/auth/register/`
Register a new user. Returns JWT pair immediately.

**Request:**
```json
{
  "username":   "john_doe",
  "email":      "john@example.com",
  "first_name": "John",
  "last_name":  "Doe",
  "password":   "SecurePass123!",
  "password2":  "SecurePass123!"
}
```

**Response 201:**
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "date_joined": "2024-01-01T00:00:00Z",
    "is_staff": false
  },
  "tokens": {
    "access":  "<jwt_access_token>",
    "refresh": "<jwt_refresh_token>"
  },
  "message": "Registration successful."
}
```

---

#### `POST /api/auth/login/`
Obtain JWT tokens with username + password.

**Request:**
```json
{ "username": "john_doe", "password": "SecurePass123!" }
```

**Response 200:**
```json
{ "access": "<jwt_access_token>", "refresh": "<jwt_refresh_token>" }
```

---

#### `POST /api/auth/token/refresh/`
Exchange a refresh token for a new access token.

**Request:**
```json
{ "refresh": "<jwt_refresh_token>" }
```

**Response 200:**
```json
{ "access": "<new_jwt_access_token>" }
```

---

#### `POST /api/auth/logout/`
Blacklist the refresh token (requires `Authorization` header).

**Request:**
```json
{ "refresh": "<jwt_refresh_token>" }
```

**Response 200:**
```json
{ "message": "Logged out successfully." }
```

---

#### `GET /api/auth/profile/`
Get current user info. 🔒 Auth required.

**Response 200:**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "date_joined": "2024-01-01T00:00:00Z",
  "is_staff": false
}
```

---

#### `PUT / PATCH /api/auth/profile/`
Update own profile. 🔒 Auth required.

**Request (PATCH):**
```json
{ "first_name": "Jonathan" }
```

---

### ── CATEGORIES ────────────────────────────────────────────────────────────

#### `GET /api/categories/`
List all categories. Public.

Query params:
| Param    | Example            | Description       |
|----------|--------------------|-------------------|
| search   | `?search=elec`     | Search by name    |
| ordering | `?ordering=name`   | Sort by field     |

**Response 200:**
```json
{
  "count": 6,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Electronics",
      "slug": "electronics",
      "description": "Phones, laptops, gadgets",
      "image": "http://127.0.0.1:8000/media/categories/elec.jpg",
      "product_count": 5,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

#### `GET /api/categories/<slug>/`
Category detail + paginated products. Public.

**Response 200:**
```json
{
  "id": 1,
  "name": "Electronics",
  "slug": "electronics",
  "product_count": 5,
  "products": {
    "count": 5,
    "results": [ ... ]
  }
}
```

---

#### `POST /api/categories/` 🔒 Admin
Create a category.

**Request:**
```json
{
  "name": "Sports",
  "slug": "sports",
  "description": "Fitness and sports equipment"
}
```

---

#### `PUT / PATCH /api/categories/<slug>/` 🔒 Admin
Update a category.

#### `DELETE /api/categories/<slug>/` 🔒 Admin
Delete a category.

---

### ── PRODUCTS ──────────────────────────────────────────────────────────────

#### `GET /api/products/`
List products with search, filter, and sort. Public.

Query params:
| Param      | Example                      | Description              |
|------------|------------------------------|--------------------------|
| q          | `?q=headphones`              | Full-text search         |
| category   | `?category=electronics`      | Filter by category slug  |
| featured   | `?featured=true`             | Only featured products   |
| min_price  | `?min_price=50`              | Minimum price            |
| max_price  | `?max_price=200`             | Maximum price            |
| ordering   | `?ordering=price`            | Sort (prefix `-` for desc)|
| page       | `?page=2`                    | Page number              |

**Response 200:**
```json
{
  "count": 10,
  "next": "http://127.0.0.1:8000/api/products/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Wireless Headphones",
      "slug": "wireless-headphones",
      "category": 1,
      "category_name": "Electronics",
      "image": "http://127.0.0.1:8000/media/products/headphones.jpg",
      "price": "129.99",
      "discount_price": "99.99",
      "effective_price": "99.99",
      "discount_pct": 23,
      "stock": 50,
      "is_in_stock": true,
      "available": true,
      "featured": true,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

#### `GET /api/products/<slug>/`
Full product detail with gallery images. Public.

**Response 200:**
```json
{
  "id": 1,
  "name": "Wireless Headphones",
  "slug": "wireless-headphones",
  "description": "Premium wireless headphones...",
  "category": {
    "id": 1, "name": "Electronics", "slug": "electronics",
    "product_count": 5
  },
  "images": [
    { "id": 1, "image": "http://.../media/products/gallery/img1.jpg", "alt_text": "" }
  ],
  "image": "http://.../media/products/headphones.jpg",
  "price": "129.99",
  "discount_price": "99.99",
  "effective_price": "99.99",
  "discount_pct": 23,
  "stock": 50,
  "is_in_stock": true,
  "available": true,
  "featured": true,
  "created_at": "...",
  "updated_at": "..."
}
```

---

#### `POST /api/products/` 🔒 Admin
Create a product.

**Request (multipart/form-data for image upload):**
```json
{
  "category_id": 1,
  "name": "Smart Watch",
  "description": "Fitness tracking smartwatch",
  "price": "199.99",
  "discount_price": "149.99",
  "stock": 30,
  "available": true,
  "featured": true
}
```

---

#### `PATCH /api/products/<slug>/` 🔒 Admin
Partial update.

```json
{ "price": "89.99", "stock": 100 }
```

#### `DELETE /api/products/<slug>/` 🔒 Admin
Delete product.

---

### ── CART ──────────────────────────────────────────────────────────────────
Cart is **session-based** — works without logging in.
The session cookie is used automatically by browsers.  
For API clients: include the session cookie from the first response.

#### `GET /api/cart/`
View current cart.

**Response 200:**
```json
{
  "items": [
    {
      "product_id": 1,
      "product_name": "Wireless Headphones",
      "product_slug": "wireless-headphones",
      "image": "http://.../media/products/headphones.jpg",
      "price": "99.99",
      "quantity": 2,
      "total_price": "199.98"
    }
  ],
  "total_items": 2,
  "total_price": "199.98"
}
```

---

#### `POST /api/cart/add/`
Add a product to the cart.

**Request:**
```json
{
  "product_id": 1,
  "quantity": 2,
  "override": false
}
```

| Field      | Required | Description                                 |
|------------|----------|---------------------------------------------|
| product_id | ✅       | ID of the product                           |
| quantity   | ✅       | Amount to add (1-100)                       |
| override   | ❌       | `true` to set quantity, `false` to add to existing |

**Response 200:**
```json
{
  "message": "\"Wireless Headphones\" added to cart.",
  "cart": { ... }
}
```

---

#### `PATCH /api/cart/update/<product_id>/`
Update quantity. Send `0` to remove.

**Request:**
```json
{ "quantity": 3 }
```

---

#### `DELETE /api/cart/remove/<product_id>/`
Remove a specific item.

**Response 200:**
```json
{
  "message": "\"Wireless Headphones\" removed from cart.",
  "cart": { "items": [], "total_items": 0, "total_price": "0.00" }
}
```

---

#### `DELETE /api/cart/clear/`
Clear entire cart.

---

### ── ORDERS ────────────────────────────────────────────────────────────────

#### `POST /api/orders/checkout/` 🔒 Auth required
Create an order from the current session cart.

**Request:**
```json
{
  "first_name": "John",
  "last_name":  "Doe",
  "email":      "john@example.com",
  "phone":      "+1-555-0123",
  "address":    "123 Main Street",
  "city":       "New York",
  "state":      "NY",
  "zip_code":   "10001",
  "country":    "USA"
}
```

**Response 201:**
```json
{
  "message": "Order created. Proceed to payment.",
  "order_number": "A1B2C3D4E5F6",
  "total_amount": "199.98",
  "order": { ... full order object ... }
}
```

---

#### `POST /api/orders/payment/intent/` 🔒 Auth required
Create a Stripe Payment Intent for the pending session order.

**Response 200:**
```json
{
  "client_secret":  "pi_xxx_secret_yyy",
  "stripe_pk":      "pk_test_...",
  "order_number":   "A1B2C3D4E5F6",
  "total_amount":   "199.98"
}
```

Use `client_secret` with Stripe.js on the frontend to complete the payment.

---

#### `POST /api/orders/payment/confirm/` 🔒 Auth required
Confirm a completed Stripe payment. Call this after Stripe's `confirmCardPayment` succeeds.

**Request:**
```json
{ "payment_intent_id": "pi_3Abc123..." }
```

**Response 200:**
```json
{
  "message": "Payment confirmed. Order is being processed.",
  "order": { ... }
}
```

---

#### `GET /api/orders/` 🔒 Auth required
List the current user's orders.

**Response 200:**
```json
{
  "count": 2,
  "results": [
    {
      "id": 1,
      "order_number": "A1B2C3",
      "total_amount": "199.98",
      "status": "processing",
      "status_label": "Processing",
      "payment_status": "completed",
      "items": [ ... ],
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

#### `GET /api/orders/<order_number>/` 🔒 Owner or Admin
Full order detail.

---

#### `GET /api/admin/orders/` 🔒 Admin only
List all orders with filters.

Query params: `?status=pending`, `?payment_status=completed`, `?search=john`

---

#### `PATCH /api/admin/orders/<id>/` 🔒 Admin only
Update order status.

**Request:**
```json
{ "status": "shipped" }
```

Valid `status` values: `pending`, `processing`, `shipped`, `delivered`, `cancelled`  
Valid `payment_status` values: `pending`, `completed`, `failed`

---

## Complete Workflow Example

### 1. Register
```http
POST /api/auth/register/
Content-Type: application/json

{
  "username": "john",
  "email": "john@test.com",
  "password": "Pass123!",
  "password2": "Pass123!"
}
```

### 2. Browse Products
```http
GET /api/products/?category=electronics&ordering=-price
```

### 3. Add to Cart
```http
POST /api/cart/add/
Content-Type: application/json

{ "product_id": 1, "quantity": 2 }
```

### 4. Checkout
```http
POST /api/orders/checkout/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@test.com",
  "phone": "5550001",
  "address": "123 Main St",
  "city": "New York",
  "state": "NY",
  "zip_code": "10001",
  "country": "USA"
}
```

### 5. Get Stripe Client Secret
```http
POST /api/orders/payment/intent/
Authorization: Bearer <access_token>
```

### 6. Confirm Payment (after Stripe.js)
```http
POST /api/orders/payment/confirm/
Authorization: Bearer <access_token>
Content-Type: application/json

{ "payment_intent_id": "pi_3Abc..." }
```

### 7. View Orders
```http
GET /api/orders/
Authorization: Bearer <access_token>
```

---

## Error Responses

All errors follow a consistent format:

```json
{ "error": "Human-readable message." }
```

Or DRF validation errors:

```json
{
  "email": ["This field is required."],
  "password": ["Passwords do not match."]
}
```

| Status | Meaning                        |
|--------|--------------------------------|
| 200    | OK                             |
| 201    | Created                        |
| 204    | Deleted                        |
| 400    | Bad request / validation error |
| 401    | Not authenticated              |
| 403    | Forbidden (wrong user/role)    |
| 404    | Not found                      |

---

## Testing

```bash
# Run all API tests
python manage.py test api

# Run a specific test class
python manage.py test api.tests.CartTests

# Run a single test method
python manage.py test api.tests.CartTests.test_add_to_cart
```

---

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open: http://127.0.0.1:8000/api/docs/
