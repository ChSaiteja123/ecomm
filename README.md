# ShopHub - Django E-Commerce Application

A full-featured e-commerce website built with Django, featuring multiple pages, shopping cart, payment processing with Stripe, user authentication, and a complete order management system.

---

## 🚀 Features

### Frontend & Backend
- **Responsive Design**: Bootstrap 5 with mobile-first approach
- **Multiple Pages**: Home, Products, Product Detail, Cart, Checkout, Payment, Profile
- **User Authentication**: Register, Login, Logout, Profile management
- **Product Management**: Categories, Products with images, Stock tracking
- **Shopping Cart**: Add/Remove/Update items, Session-based cart
- **Search & Filter**: Product search, category filtering, sorting
- **Payment Integration**: Stripe payment processing
- **Order Management**: Complete order tracking with status updates
- **Admin Dashboard**: Full CRUD operations for products, categories, orders

### User Features
- Browse products by category
- Search products
- View product details with image gallery
- Add to cart with quantity selection
- Update cart quantities
- Secure checkout process
- Credit card payment (Stripe)
- Order history
- User profile

---

## 📁 Project Structure

```
ecommerce/
├── core/                  # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/                 # Store app (products, home)
│   ├── models.py          # Product, Category, ProductImage models
│   ├── views.py           # Product listing, details, search
│   ├── urls.py
│   ├── admin.py
│   └── management/        # Custom commands
│       └── commands/
│           └── load_sample_data.py
├── accounts/              # User authentication
│   ├── views.py           # Login, Register, Profile
│   ├── forms.py           # User forms
│   └── urls.py
├── cart/                  # Shopping cart
│   ├── cart.py            # Cart class
│   ├── views.py           # Cart operations
│   ├── context_processors.py
│   └── urls.py
├── orders/                # Order management
│   ├── models.py          # Order, OrderItem models
│   ├── views.py           # Checkout, Payment
│   ├── forms.py
│   ├── admin.py
│   └── urls.py
├── templates/             # HTML templates
│   ├── base.html
│   ├── store/
│   ├── accounts/
│   ├── cart/
│   └── orders/
├── static/                # Static files (CSS, JS, images)
├── media/                 # Uploaded files
├── manage.py
└── requirements.txt
```

---

## 🛠️ Installation & Setup

### 1. Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### 2. Clone or Download the Project
```bash
cd ecommerce
```

### 3. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Environment Variables
Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Edit `.env` and add your settings:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Stripe Keys (Get from https://stripe.com/docs/keys)
STRIPE_PUBLIC_KEY=pk_test_your_public_key
STRIPE_SECRET_KEY=sk_test_your_secret_key
```

### 6. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser
```bash
python manage.py createsuperuser
```

### 8. Load Sample Data (Optional)
```bash
python manage.py load_sample_data
```

### 9. Create Media Directories
```bash
# Windows
mkdir media\products
mkdir media\categories

# Linux/Mac
mkdir -p media/products media/categories
```

### 10. Run Development Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

---

## 🔑 Admin Panel

Access the admin panel at: `http://127.0.0.1:8000/admin/`

### Add Products:
1. Login with superuser credentials
2. Go to **Store → Products → Add Product**
3. Fill in product details and upload image
4. Set featured products to appear on homepage
5. Create categories from **Store → Categories**

---

## 💳 Payment Setup (Stripe)

### 1. Get Stripe API Keys
1. Sign up at [stripe.com](https://stripe.com)
2. Go to **Developers → API Keys**
3. Copy **Publishable key** and **Secret key**
4. Add them to `.env` file

### 2. Test Card Numbers
Use these test cards for payment testing:

| Card Number         | Brand      | Result  |
|---------------------|------------|---------|
| 4242 4242 4242 4242 | Visa       | Success |
| 4000 0000 0000 9995 | Visa       | Decline |
| 5555 5555 5555 4444 | Mastercard | Success |

- **Expiry**: Any future date
- **CVC**: Any 3 digits
- **ZIP**: Any 5 digits

---

## 📱 Pages & URLs

| Page              | URL                         | Description                  |
|-------------------|-----------------------------|------------------------------|
| Home              | `/`                         | Homepage with featured items |
| Products          | `/products/`                | All products with filters    |
| Product Detail    | `/product/<slug>/`          | Single product view          |
| Category          | `/category/<slug>/`         | Products by category         |
| Cart              | `/cart/`                    | Shopping cart                |
| Checkout          | `/orders/checkout/`         | Shipping information         |
| Payment           | `/orders/payment/`          | Stripe payment form          |
| Order Success     | `/orders/payment/success/`  | Confirmation page            |
| Order Detail      | `/orders/order/<number>/`   | Order details                |
| Login             | `/accounts/login/`          | User login                   |
| Register          | `/accounts/register/`       | User registration            |
| Profile           | `/accounts/profile/`        | User profile & orders        |
| About             | `/about/`                   | About page                   |
| Contact           | `/contact/`                 | Contact page                 |
| Admin             | `/admin/`                   | Django admin panel           |

---

## 🎨 Customization

### Change Brand Name
Edit `templates/base.html` and replace "ShopHub" with your brand name

### Modify Colors
In `templates/base.html`, update CSS variables:
```css
:root {
    --primary-color: #0d6efd;  /* Change this */
    --secondary-color: #6c757d;
}
```

### Add Logo
Replace the icon in navbar:
```html
<a class="navbar-brand" href="{% url 'store:home' %}">
    <img src="{% static 'logo.png' %}" height="30"> Your Brand
</a>
```

---

## 📦 Features Breakdown

### User Authentication
- User registration with email validation
- Secure login/logout
- Password validation
- Profile page with order history

### Product Management
- Multiple product images
- Product categories
- Stock tracking
- Featured products
- Discount pricing
- Product search & filtering
- Sorting (price, name, newest)
- Pagination

### Shopping Cart
- Session-based cart (works without login)
- Add/remove/update quantities
- Real-time cart count in navbar
- Cart summary
- Stock validation

### Checkout & Payment
- Multi-step checkout
- Shipping information form
- Stripe payment integration
- Payment success/failure handling
- Order confirmation emails (console in dev)

### Order Management
- Unique order numbers
- Order status tracking
- Order history
- Detailed order view
- Admin order management

---

## 🔧 Troubleshooting

### Images Not Showing
1. Run `python manage.py collectstatic`
2. Ensure `MEDIA_URL` and `MEDIA_ROOT` in settings
3. Check `urls.py` has media URL configuration

### Cart Not Working
1. Ensure sessions middleware is enabled
2. Check `CART_SESSION_ID` in settings
3. Clear browser cache/cookies

### Payment Failing
1. Verify Stripe keys in `.env`
2. Use test card: 4242 4242 4242 4242
3. Check browser console for errors
4. Ensure JavaScript is enabled

### Database Errors
```bash
# Delete migrations and database
rm db.sqlite3
rm */migrations/000*.py

# Recreate
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

---

## 🚀 Production Deployment

### Prerequisites
- Set `DEBUG=False` in `.env`
- Add your domain to `ALLOWED_HOSTS`
- Use PostgreSQL instead of SQLite
- Set up real email backend
- Use environment variables for secrets

### Static Files
```bash
python manage.py collectstatic
```

### Security Checklist
- [ ] Change `SECRET_KEY`
- [ ] Set `DEBUG=False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use HTTPS
- [ ] Set up CSRF protection
- [ ] Configure secure cookies
- [ ] Use production database
- [ ] Set up email backend
- [ ] Configure Stripe webhook

---

## 📝 Technologies Used

- **Backend**: Django 4.2
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Database**: SQLite (dev), PostgreSQL (prod)
- **Payment**: Stripe
- **Forms**: django-crispy-forms
- **Images**: Pillow
- **Static Files**: WhiteNoise

---

## 📄 License

This project is open source and available for educational purposes.

---

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

## 📞 Support

For issues or questions, please create an issue in the repository.

---

## ✨ Future Enhancements

- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Email notifications
- [ ] Order tracking
- [ ] Multiple payment methods
- [ ] Social authentication
- [ ] Product recommendations
- [ ] Coupon/discount codes
- [ ] Inventory management
- [ ] Sales analytics dashboard

---

**Happy Shopping! 🛒**
