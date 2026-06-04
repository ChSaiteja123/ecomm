# 🚀 Quick Reference Card

## Installation (One-Time Setup)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py migrate

# 3. Create admin user
python manage.py createsuperuser

# 4. Load sample data
python manage.py load_sample_data

# 5. Start server
python manage.py runserver
```

---

## 🌐 URLs

| Page | URL | Description |
|------|-----|-------------|
| **Homepage** | http://127.0.0.1:8000/ | Landing page |
| **Products** | http://127.0.0.1:8000/products/ | All products |
| **Cart** | http://127.0.0.1:8000/cart/ | Shopping cart |
| **Login** | http://127.0.0.1:8000/accounts/login/ | User login |
| **Register** | http://127.0.0.1:8000/accounts/register/ | Sign up |
| **Profile** | http://127.0.0.1:8000/accounts/profile/ | User profile |
| **Admin** | http://127.0.0.1:8000/admin/ | Admin panel |

---

## 🔑 Test Accounts

### Admin Login
- **URL**: http://127.0.0.1:8000/admin/
- **Username**: (your created superuser)
- **Password**: (your password)

### Test Payment (Stripe)
- **Card**: 4242 4242 4242 4242
- **Expiry**: Any future date (12/25)
- **CVC**: Any 3 digits (123)

---

## 📋 Admin Panel Quick Actions

### Products
```
Add:    /admin/store/product/add/
List:   /admin/store/product/
```

### Categories
```
Add:    /admin/store/category/add/
List:   /admin/store/category/
```

### Orders
```
List:   /admin/orders/order/
Pending: /admin/orders/order/?status__exact=pending
```

### Users
```
Add:    /admin/auth/user/add/
List:   /admin/auth/user/
```

---

## 🛠️ Common Commands

```bash
# Run development server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data
python manage.py load_sample_data

# Collect static files
python manage.py collectstatic

# Run Django shell
python manage.py shell

# Check for issues
python manage.py check
```

---

## 📂 Project Structure

```
ecommerce/
├── core/           # Project settings
├── store/          # Products & categories
├── accounts/       # User authentication
├── cart/           # Shopping cart
├── orders/         # Orders & payment
├── templates/      # HTML templates
├── static/         # CSS, JS (auto-created)
├── media/          # Uploaded files
└── manage.py       # Django CLI
```

---

## 🎯 Quick Test Flow

### User Journey (5 minutes)
```
1. Register → /accounts/register/
2. Browse → /products/
3. View Product → Click any product
4. Add to Cart → Click "Add to Cart"
5. Checkout → Click cart → "Proceed to Checkout"
6. Payment → Use 4242 4242 4242 4242
7. Success! → View in Profile
```

### Admin CRUD (2 minutes)
```
1. Login → /admin/
2. Add Product → Store → Products → Add
3. View Products → Store → Products
4. Edit Product → Click product name
5. Delete → Click product → Delete button
```

---

## 💡 Tips

### Add Product with Image
1. Admin → Store → Products → Add Product
2. Fill: Name, Category, Price, Stock
3. Upload image (Choose File)
4. Check "Available" and "Featured"
5. Save

### Process Order
1. Admin → Orders → Orders
2. Click order number
3. Change Status: "Processing" → "Shipped"
4. Save

### Create Staff User
1. Admin → Users → Add User
2. Username + Password
3. Check: "Active" ✓ and "Staff status" ✓
4. Save

---

## 🐛 Troubleshooting

### Can't see images?
```bash
# Check media folder exists
mkdir media/products media/categories

# Ensure DEBUG = True in settings
```

### Cart not working?
```python
# Check settings.py has:
CART_SESSION_ID = 'cart'
```

### Payment fails?
```
# Use exact test card: 4242 4242 4242 4242
# Check Stripe keys in .env
```

### Admin not styled?
```bash
python manage.py collectstatic
```

---

## 📱 Features Checklist

- [x] User registration & login
- [x] Product browsing with search
- [x] Shopping cart
- [x] Checkout form
- [x] Payment processing (Stripe)
- [x] Order history
- [x] Admin panel with CRUD
- [x] Responsive design

---

## 🆘 Need Help?

1. Check **README.md** for full documentation
2. See **ADMIN_GUIDE.md** for admin operations
3. Read **USER_WORKFLOW.md** for user journey
4. Review **TROUBLESHOOTING.md** for issues

---

**Quick links:**
- [Full Documentation](README.md)
- [Quick Start](QUICKSTART.md)
- [Admin Guide](ADMIN_GUIDE.md)
- [User Workflow](USER_WORKFLOW.md)

---

**Ready to go! 🚀**
