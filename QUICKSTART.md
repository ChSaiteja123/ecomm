# Quick Start Guide - ShopHub E-Commerce

Get the application running in 5 minutes!

---

## 🚀 Quick Setup (Windows)

### 1. Open Terminal in Project Directory
```cmd
cd ecommerce
```

### 2. Create Virtual Environment
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```cmd
pip install -r requirements.txt
```

### 4. Setup Database
```cmd
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
```cmd
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 6. Load Sample Data
```cmd
python manage.py load_sample_data
```

### 7. Run Server
```cmd
python manage.py runserver
```

### 8. Open Browser
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## 📝 Important Notes

### Add Product Images
1. Login to admin panel: http://127.0.0.1:8000/admin/
2. Go to **Store → Products**
3. Click on a product
4. Upload an image
5. Save

### Test Payment
Payment is configured for **Stripe test mode**:
- **Test Card**: 4242 4242 4242 4242
- **Expiry**: Any future date (e.g., 12/25)
- **CVC**: Any 3 digits (e.g., 123)

### Default Setup
- Debug mode: **ON**
- Database: **SQLite** (db.sqlite3)
- Payment: **Stripe test keys** (update in `.env` for real transactions)

---

## 🎯 Quick Actions

### Browse Products
1. Go to homepage
2. Click **Shop Now** or **Products** in navbar
3. Browse or search for products

### Make a Purchase
1. Click on any product
2. Click **Add to Cart**
3. Go to cart (cart icon in navbar)
4. Click **Proceed to Checkout** (login first if needed)
5. Fill shipping information
6. Click **Continue to Payment**
7. Use test card: **4242 4242 4242 4242**
8. Complete payment

### View Order History
1. Login
2. Click your username in navbar
3. Click **Profile**
4. View all your orders

---

## 🔧 Troubleshooting

### "No module named X"
```cmd
pip install -r requirements.txt
```

### "No such table"
```cmd
python manage.py migrate
```

### Products have no images
Login to admin and upload images for each product.

### Payment not working
Stripe keys are for testing. Use test card: 4242 4242 4242 4242

---

## 📱 Available Pages

| Page | URL |
|------|-----|
| Home | http://127.0.0.1:8000/ |
| Products | http://127.0.0.1:8000/products/ |
| Cart | http://127.0.0.1:8000/cart/ |
| Login | http://127.0.0.1:8000/accounts/login/ |
| Register | http://127.0.0.1:8000/accounts/register/ |
| Admin | http://127.0.0.1:8000/admin/ |

---

## 🎓 Next Steps

1. Read full **README.md** for detailed documentation
2. Customize the design in `templates/base.html`
3. Add more products via admin panel
4. Get real Stripe keys from stripe.com for production
5. Deploy to production server

---

**You're all set! Start shopping! 🛒**
