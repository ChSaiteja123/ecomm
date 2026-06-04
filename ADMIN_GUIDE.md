# Admin Panel Guide - Complete CRUD Operations

This guide covers all admin panel operations including CRUD (Create, Read, Update, Delete) for products, categories, orders, and user management.

---

## 🔐 Accessing Admin Panel

### Step 1: Create Superuser (First Time Only)
```bash
python manage.py createsuperuser
```

**Enter:**
- Username: `admin` (or your choice)
- Email: `admin@shophub.com`
- Password: `admin123` (use a strong password)

### Step 2: Login to Admin
1. Start server: `python manage.py runserver`
2. Open browser: http://127.0.0.1:8000/admin/
3. Enter your superuser credentials
4. Click **Log in**

---

## 📊 Admin Dashboard Overview

After login, you'll see:

```
DJANGO ADMINISTRATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

AUTHENTICATION AND AUTHORIZATION
├── Groups
└── Users

CART
└── (No models)

ORDERS
├── Orders
└── Order items

STORE
├── Categories
├── Products
└── Product images
```

---

## 🏪 STORE MANAGEMENT (Products & Categories)

### ✅ CATEGORY CRUD OPERATIONS

#### CREATE Category
1. Click **Store → Categories → Add Category**
2. Fill in fields:
   - **Name**: `Electronics`
   - **Slug**: Auto-filled (or customize)
   - **Description**: `Latest electronic gadgets and devices`
   - **Image**: Upload category image (optional)
3. Click **Save**

**Result**: Category created and appears in category list

#### READ Categories
1. Click **Store → Categories**
2. View list of all categories with:
   - Name
   - Slug
   - Created date
3. Use search box to find specific category
4. Click any category name to view details

#### UPDATE Category
1. Go to **Store → Categories**
2. Click on category name (e.g., "Electronics")
3. Modify any field:
   - Change name
   - Update description
   - Replace image
4. Click **Save** or **Save and continue editing**

#### DELETE Category
1. Go to **Store → Categories**
2. **Option A - Single Delete**:
   - Click category name
   - Scroll down
   - Click **Delete** button (bottom left)
   - Confirm deletion
3. **Option B - Bulk Delete**:
   - Check boxes next to categories
   - Select action: "Delete selected categories"
   - Click **Go**
   - Confirm deletion

---

### ✅ PRODUCT CRUD OPERATIONS

#### CREATE Product
1. Click **Store → Products → Add Product**
2. Fill in all fields:
   
   **Basic Info:**
   - **Category**: Select from dropdown (e.g., Electronics)
   - **Name**: `Wireless Headphones Pro`
   - **Slug**: Auto-filled (or customize: `wireless-headphones-pro`)
   - **Description**: 
     ```
     Premium wireless headphones with active noise cancellation.
     Battery life: 30 hours. Bluetooth 5.0 connectivity.
     ```
   
   **Pricing:**
   - **Price**: `129.99`
   - **Discount price**: `99.99` (optional)
   
   **Inventory:**
   - **Stock**: `50`
   - **Available**: ✓ (checked)
   - **Featured**: ✓ (checked for homepage display)
   
   **Image:**
   - Click **Choose File**
   - Upload product image (JPG/PNG)
   
   **Product Images (Gallery):**
   - Add multiple images in the inline section
   - Click **Add another Product image**
   - Upload additional images
   
3. Click **Save** or **Save and add another**

**Result**: Product created and visible on website

#### READ Products
1. Click **Store → Products**
2. View product list with columns:
   - Name
   - Category
   - Price
   - Discount Price
   - Stock
   - Available
   - Featured
   - Created Date

**Filters (Right Sidebar):**
- By available status
- By featured status
- By category
- By date

**Search:**
- Use search box to find products by name/description

**Quick Edit (Inline):**
- Edit price, stock, available, featured directly in list
- Click **Save** at bottom

#### UPDATE Product
1. Go to **Store → Products**
2. Click product name
3. Modify any field:
   - Change price
   - Update stock quantity
   - Toggle availability
   - Replace image
   - Add gallery images
4. Click **Save**

**Quick Inline Update:**
1. From product list, edit directly:
   - Change price: Type new value
   - Update stock: Change number
   - Toggle checkboxes (Available, Featured)
2. Scroll down and click **Save**

#### DELETE Product
1. Go to **Store → Products**
2. **Single Delete**:
   - Click product name
   - Scroll down
   - Click **Delete** button
   - Confirm: "Yes, I'm sure"
3. **Bulk Delete**:
   - Check multiple products
   - Action: "Delete selected products"
   - Click **Go**
   - Confirm

---

## 📦 ORDER MANAGEMENT

### ✅ ORDER CRUD OPERATIONS

#### CREATE Order (Manual - Admin)
1. Click **Orders → Orders → Add Order**
2. Fill in details:
   
   **User Info:**
   - **User**: Select existing user
   - **Order number**: Auto-generated (or enter manually)
   
   **Customer Details:**
   - **First name**: `John`
   - **Last name**: `Doe`
   - **Email**: `john@example.com`
   - **Phone**: `+1-555-0123`
   
   **Shipping Address:**
   - **Address**: `123 Main Street`
   - **City**: `New York`
   - **State**: `NY`
   - **Zip code**: `10001`
   - **Country**: `USA`
   
   **Order Details:**
   - **Total amount**: `199.99`
   - **Status**: Select from dropdown (pending/processing/shipped/delivered/cancelled)
   - **Payment status**: Select (pending/completed/failed)
   - **Payment method**: `stripe`
   
   **Order Items (Inline):**
   - Click **Add another Order item**
   - **Product**: Search and select product
   - **Price**: Enter price
   - **Quantity**: Enter quantity
   - Add more items as needed
   
3. Click **Save**

#### READ Orders
1. Click **Orders → Orders**
2. View all orders with:
   - Order Number
   - User
   - Email
   - Total Amount
   - Status
   - Payment Status
   - Created Date

**Filters:**
- By status (pending, processing, shipped, delivered, cancelled)
- By payment status
- By date

**Search:**
- Search by order number, email, customer name

**View Details:**
- Click order number to see full details
- See all items in the order
- View shipping address
- Check payment information

#### UPDATE Order
1. Go to **Orders → Orders**
2. Click order number
3. Update:
   - **Status**: Change from "Processing" to "Shipped"
   - **Payment status**: Update payment status
   - Modify shipping address if needed
   - Add notes (if field exists)
4. Click **Save**

**Common Updates:**
- Mark as shipped: Status → `shipped`
- Confirm payment: Payment status → `completed`
- Cancel order: Status → `cancelled`

#### DELETE Order
1. Go to **Orders → Orders**
2. Click order number
3. Scroll down
4. Click **Delete** button
5. Confirm deletion

**⚠️ Note**: Deleting orders removes order history. Consider marking as "cancelled" instead.

---

## 👥 USER MANAGEMENT

### ✅ USER CRUD OPERATIONS

#### CREATE User
1. Click **Authentication and Authorization → Users → Add User**
2. **Step 1 - Credentials:**
   - **Username**: `johndoe`
   - **Password**: Enter password
   - **Password confirmation**: Re-enter password
   - Click **Save and continue editing**

3. **Step 2 - Personal Info:**
   - **First name**: `John`
   - **Last name**: `Doe`
   - **Email address**: `john@example.com`
   
   **Permissions:**
   - **Active**: ✓ (user can log in)
   - **Staff status**: ✓ (if admin access needed)
   - **Superuser status**: ✓ (if full admin rights needed)
   
   **Groups**: Assign user to groups (optional)
   
4. Click **Save**

#### READ Users
1. Click **Authentication and Authorization → Users**
2. View all users with:
   - Username
   - Email
   - First name
   - Last name
   - Staff status
   - Active status

**Filters:**
- By staff status
- By superuser status
- By active status
- By date joined

**Search:**
- Search by username, email, first name, last name

#### UPDATE User
1. Go to **Users** list
2. Click username
3. Update fields:
   - Change email
   - Update name
   - Change password (click "this form" link)
   - Modify permissions
   - Toggle active status (deactivate account)
   - Change staff/superuser status
4. Click **Save**

**Change Password:**
1. Click user
2. Click link: "change password form"
3. Enter new password twice
4. Click **Change password**

#### DELETE User
1. Go to **Users** list
2. Click username
3. Scroll down
4. Click **Delete** button
5. Confirm: Review related objects that will be deleted (orders, etc.)
6. Click **Yes, I'm sure**

**⚠️ Best Practice**: Instead of deleting, set **Active** to unchecked to deactivate account.

---

## 🔍 ADVANCED ADMIN FEATURES

### Bulk Actions

**Bulk Update Products:**
1. Go to **Products** list
2. Check multiple products
3. Select action from dropdown:
   - Delete selected products
   - (Custom actions can be added)
4. Click **Go**

**Quick Edit in List:**
1. Product list has editable columns:
   - Price
   - Stock
   - Available
   - Featured
2. Edit directly in table
3. Click **Save** at bottom

### Filters & Search

**Use Filters (Right Sidebar):**
- Filter products by category
- Filter by availability
- Filter by featured status
- Filter by date created

**Search Functionality:**
- Products: Search by name, description
- Orders: Search by order number, email, customer name
- Users: Search by username, email, name
- Categories: Search by name

### Date Hierarchy
- Products and Orders have date navigation
- Click year → month → day to drill down

---

## 📝 COMMON WORKFLOWS

### Workflow 1: Add New Product

```
1. Create Category (if new)
   Admin → Store → Categories → Add Category
   
2. Add Product
   Admin → Store → Products → Add Product
   - Select category
   - Enter name, price, description
   - Upload main image
   - Set stock quantity
   - Check "Available" and "Featured"
   - Save
   
3. Add Gallery Images
   - While editing product
   - Scroll to "Product Images" section
   - Add multiple images
   - Save
   
4. Verify on Website
   - Go to homepage
   - Product appears in Featured section
```

### Workflow 2: Process Customer Order

```
1. View New Order
   Admin → Orders → Orders
   - See order marked "Pending"
   
2. Review Order Details
   - Click order number
   - Check items ordered
   - Verify payment status: "Completed"
   - Note shipping address
   
3. Update Order Status
   - Change Status: "Processing"
   - Save
   
4. Ship Order
   - Change Status: "Shipped"
   - Add tracking info (if field exists)
   - Save
   
5. Complete Order
   - Change Status: "Delivered"
   - Save
```

### Workflow 3: Manage Out of Stock Product

```
1. Find Product
   Admin → Store → Products
   - Search for product name
   
2. Update Stock
   - Click product
   - Change Stock: from 0 to 50
   - Change Available: ✓ (checked)
   - Save
   
3. Verify
   - Go to product page on site
   - "Add to Cart" button now active
```

### Workflow 4: Create Admin User for Staff

```
1. Add User
   Admin → Users → Add User
   - Username: staffuser
   - Set password
   - Save
   
2. Set Permissions
   - First name, Last name, Email
   - Check: Active ✓
   - Check: Staff status ✓
   - Superuser: ☐ (unchecked for limited access)
   - Save
   
3. Grant Specific Permissions
   - Scroll to "User permissions"
   - Select: Can add product, Can change product
   - Save
   
4. Staff Can Now Login
   - Staff user logs in at /admin/
   - Can only manage products (limited access)
```

---

## 🛡️ ADMIN SECURITY BEST PRACTICES

1. **Strong Passwords**: Always use complex passwords for admin accounts
2. **Limited Permissions**: Don't give everyone superuser status
3. **Regular Audits**: Check user list periodically
4. **Deactivate, Don't Delete**: Uncheck "Active" instead of deleting users
5. **Backup Database**: Regular backups before bulk operations

---

## 📊 ADMIN DASHBOARD SUMMARY

| Module | Create | Read | Update | Delete |
|--------|--------|------|--------|--------|
| **Categories** | ✅ Add new | ✅ List/Search | ✅ Edit details | ✅ Remove |
| **Products** | ✅ Add new | ✅ List/Filter | ✅ Edit/Quick edit | ✅ Bulk delete |
| **Orders** | ✅ Manual create | ✅ View/Search | ✅ Update status | ✅ Remove |
| **Users** | ✅ Add staff | ✅ List/Search | ✅ Edit permissions | ✅ Remove |
| **Images** | ✅ Upload | ✅ View gallery | ✅ Replace | ✅ Remove |

---

## 🎯 Quick Reference Commands

```bash
# Create superuser
python manage.py createsuperuser

# Access admin
http://127.0.0.1:8000/admin/

# Load sample data
python manage.py load_sample_data

# Create database backup
# Windows
copy db.sqlite3 db.backup.sqlite3

# Linux/Mac
cp db.sqlite3 db.backup.sqlite3
```

---

## ✅ Testing CRUD Operations

### Test Checklist:

**Products:**
- [ ] Create new product
- [ ] Upload product image
- [ ] View product in list
- [ ] Update product price
- [ ] Delete product

**Categories:**
- [ ] Create category
- [ ] Assign products to category
- [ ] Edit category name
- [ ] Delete empty category

**Orders:**
- [ ] View customer orders
- [ ] Update order status
- [ ] Search orders by number
- [ ] Filter by date

**Users:**
- [ ] Create new user
- [ ] Set as staff
- [ ] Change user password
- [ ] Deactivate user

---

**Admin Panel is fully operational with complete CRUD functionality! 🎉**
