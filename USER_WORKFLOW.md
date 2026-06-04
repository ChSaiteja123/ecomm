# Complete User Workflow - Registration to Order Placement

This guide demonstrates the complete user journey from registration to placing an order with payment.

---

## 🎯 Complete User Journey

```
Register → Login → Browse Products → Add to Cart → Checkout → Payment → Order Confirmation
```

---

## 👤 STEP 1: USER REGISTRATION

### Access Registration Page
1. Open browser: http://127.0.0.1:8000/
2. Click **Register** in the navbar (top right)
3. Or go directly to: http://127.0.0.1:8000/accounts/register/

### Fill Registration Form

**Form Fields:**
- **Username**: `john_doe` (unique username)
- **First Name**: `John`
- **Last Name**: `Doe`
- **Email**: `john.doe@example.com` (unique email)
- **Password**: `SecurePass123!` (minimum 8 characters)
- **Confirm Password**: `SecurePass123!` (must match)

### Submit Registration
1. Click **Register** button
2. System validates:
   - Username not taken
   - Email not registered
   - Passwords match
   - Password strength requirements met
3. **Success**: Automatically logged in and redirected to homepage
4. Message appears: "Welcome john_doe! Your account has been created."

---

## 🔐 STEP 2: USER LOGIN

### Access Login Page
1. Click **Login** in navbar
2. Or go to: http://127.0.0.1:8000/accounts/login/

### Enter Credentials
- **Username**: `john_doe`
- **Password**: `SecurePass123!`

### Submit Login
1. Click **Login** button
2. **Success**: Redirected to homepage
3. Message: "Welcome back, john_doe!"
4. Navbar now shows: Username dropdown and Cart icon

---

## 🛍️ STEP 3: BROWSE PRODUCTS

### View Homepage
**Featured Sections:**
- Hero banner with "Shop Now" button
- Category tiles (6 categories)
- Featured Products (up to 8 products)
- New Arrivals (4 latest products)
- Features section (Free shipping, Easy returns, etc.)

### Navigate to Products Page
1. Click **Products** in navbar
2. Or click **Shop Now** button
3. URL: http://127.0.0.1:8000/products/

### Filter & Search

**Filter by Category:**
1. Use sidebar on left
2. Click any category (e.g., "Electronics")
3. Products filtered to that category

**Search Products:**
1. Use search bar in navbar
2. Type: "headphones"
3. Press Enter or click search icon
4. See matching products

**Sort Products:**
1. Use sort dropdown (top right)
2. Options:
   - Newest
   - Price: Low to High
   - Price: High to Low
   - Name
3. Products reorder accordingly

### View Product Details
1. Click on any product card
2. See:
   - Large product image
   - Product name and description
   - Category badge
   - Stock status badge
   - Price (with discount if applicable)
   - Quantity selector
   - "Add to Cart" button
   - Related products section

---

## 🛒 STEP 4: ADD TO CART

### Add Single Product
1. On product detail page
2. **Adjust Quantity**:
   - Click **+** button to increase
   - Click **-** button to decrease
   - Or type number directly (1-50)
3. Click **Add to Cart** button
4. Success message: "Wireless Headphones added to cart."
5. Redirected to cart page
6. **Cart badge** in navbar updates (shows item count)

### Add Multiple Products
1. Go back to products page (click "Products" in navbar)
2. Click another product
3. Set quantity
4. Click **Add to Cart**
5. Cart count increases

### View Cart
1. Click **Cart** icon in navbar
2. Or go to: http://127.0.0.1:8000/cart/
3. See all items with:
   - Product image
   - Product name
   - Unit price
   - Quantity (editable)
   - Remove button

---

## ✏️ STEP 5: MANAGE CART

### Update Quantity
1. In cart page
2. Change number in quantity field
3. Click **Update** button
4. Success message: "Cart updated."
5. Total price recalculates

### Remove Item
1. Click red **trash icon** (🗑️) button
2. Item removed immediately
3. Message: "Product removed from cart."
4. Total updates

### Continue Shopping
1. Click **Continue Shopping** button
2. Returns to products page
3. Cart is saved (session-based)

### Clear Entire Cart
1. Click **Clear Cart** button
2. All items removed
3. Message: "Cart cleared."
4. Shows empty cart message

---

## 📋 STEP 6: CHECKOUT (Shipping Information)

### Proceed to Checkout
1. From cart page
2. Click **Proceed to Checkout** button (green, prominent)
3. **Must be logged in** (otherwise redirected to login)
4. URL: http://127.0.0.1:8000/orders/checkout/

### Fill Shipping Form

**Form Pre-filled (if available):**
- First Name: `John` (from user account)
- Last Name: `Doe`
- Email: `john.doe@example.com`

**Complete Address Fields:**
- **Phone**: `+1-555-0123`
- **Address**: `123 Main Street, Apt 4B`
- **City**: `New York`
- **State**: `NY`
- **ZIP Code**: `10001`
- **Country**: `USA`

### Review Order Summary
**Right sidebar shows:**
- Each product with quantity
- Individual prices
- Subtotal
- Shipping: Free
- **Total Amount**

### Submit Checkout
1. Review all information
2. Click **Continue to Payment** button (large, bottom of form)
3. Order is created in database
4. Redirected to payment page

---

## 💳 STEP 7: PAYMENT (Stripe)

### Payment Page
URL: http://127.0.0.1:8000/orders/payment/

**Displays:**
- Order number (e.g., `#A1B2C3D4E5F6`)
- Total amount in large text
- Stripe payment form (card input)
- Secure payment badge
- Test card information box

### Enter Payment Details

**Use Test Card:**
- **Card Number**: `4242 4242 4242 4242`
- **Expiry Date**: `12/25` (any future date)
- **CVC**: `123` (any 3 digits)
- **ZIP**: `10001` (any 5 digits)

**Card Element:**
- Single input field (Stripe's secure element)
- Real-time validation
- Shows card brand icon (Visa)

### Submit Payment
1. Click **Pay $199.99** button (green, large)
2. Button shows loading spinner
3. Stripe processes payment (test mode)
4. On success: Redirected to success page

**Payment Processing:**
- Payment intent created
- Stripe validates card
- Payment confirmed
- Order status updated: "Processing"
- Payment status: "Completed"
- Cart cleared

---

## ✅ STEP 8: ORDER CONFIRMATION

### Payment Success Page
URL: http://127.0.0.1:8000/orders/payment/success/

**Displays:**
- ✓ Large green checkmark icon
- "Order Placed Successfully!" heading
- "Thank you for your purchase"
- Order number in highlighted box
- Confirmation email notice
- Two action buttons:
  - **View Order Details** (primary)
  - **Continue Shopping** (secondary)

### View Order Details
1. Click **View Order Details**
2. URL: http://127.0.0.1:8000/orders/order/ORDER_NUMBER/
3. See complete order information:

**Order Information Card:**
- Order number
- Order date
- Order status badge (Processing)

**Items Ordered Table:**
- Product names (clickable)
- Unit prices
- Quantities
- Subtotals
- Grand total

**Shipping Address Card:**
- Complete delivery address
- Phone number

**Payment Information Card:**
- Payment status: Completed ✓
- Payment method: Stripe

---

## 👤 STEP 9: VIEW ORDER HISTORY

### Access Profile
1. Click username in navbar (top right)
2. Select **Profile** from dropdown
3. Or go to: http://127.0.0.1:8000/accounts/profile/

### Profile Page Layout

**Left Panel:**
- User avatar (icon)
- Full name
- Email
- Member since date

**Right Panel - Order History Table:**
- Order Number (clickable)
- Date
- Total Amount
- Status Badge (color-coded)
- View button

### View Past Order
1. Click **View** button on any order
2. See complete order details (same as Step 8)
3. Track order status:
   - Pending (Yellow badge)
   - Processing (Blue badge)
   - Shipped (Info badge)
   - Delivered (Green badge)
   - Cancelled (Red badge)

---

## 🔄 Complete Flow Example

### Scenario: John Orders Headphones

```
1. REGISTER
   ✓ john_doe registers with email
   ✓ Auto-logged in

2. BROWSE
   ✓ Views homepage
   ✓ Clicks "Electronics" category
   ✓ Sees "Wireless Headphones Pro"

3. VIEW PRODUCT
   ✓ Clicks product
   ✓ Reads description
   ✓ Sees price: $129.99 → $99.99 (discount!)
   ✓ Stock: 50 available

4. ADD TO CART
   ✓ Quantity: 2
   ✓ Clicks "Add to Cart"
   ✓ Cart badge shows: 2

5. REVIEW CART
   ✓ Opens cart
   ✓ Sees 2 headphones
   ✓ Total: $199.98

6. CHECKOUT
   ✓ Clicks "Proceed to Checkout"
   ✓ Fills shipping address
   ✓ Phone: +1-555-0123
   ✓ Address: 123 Main St, NY 10001
   ✓ Clicks "Continue to Payment"

7. PAYMENT
   ✓ Order created: #A1B2C3
   ✓ Enters test card: 4242...
   ✓ Clicks "Pay $199.98"
   ✓ Payment successful

8. CONFIRMATION
   ✓ "Order Placed Successfully!"
   ✓ Order #A1B2C3 confirmed
   ✓ Cart cleared

9. ORDER HISTORY
   ✓ Goes to Profile
   ✓ Sees order in history
   ✓ Status: Processing
   ✓ Can view details anytime
```

---

## 🎭 Testing Different User Scenarios

### Scenario 1: Guest Browsing (Not Logged In)
```
1. Open homepage (not logged in)
2. Browse products ✓
3. View product details ✓
4. Add to cart ✓
5. View cart ✓
6. Click "Proceed to Checkout"
7. → Redirected to LOGIN page
8. After login → Returns to checkout ✓
```

### Scenario 2: Out of Stock Product
```
1. Admin sets product stock = 0
2. User views product
3. Sees "Out of Stock" badge
4. "Add to Cart" button DISABLED
5. Cannot add to cart
```

### Scenario 3: Payment Failure
```
1. Proceed through checkout normally
2. Use failing test card: 4000 0000 0000 9995
3. Enter payment details
4. Click "Pay"
5. Error message appears
6. Can retry with valid card
```

### Scenario 4: Multiple Items, Update Cart
```
1. Add Product A (qty: 2)
2. Add Product B (qty: 1)
3. Add Product C (qty: 3)
4. Go to cart
5. Update Product A qty to 5
6. Remove Product B
7. Proceed with A + C only
```

---

## 📊 User Flow Diagram

```
                    START
                      |
                 [Homepage]
                      |
           ┌──────────┴──────────┐
           │                     │
      [Register]            [Login]
           │                     │
           └──────────┬──────────┘
                      │
              [Browse Products]
                      │
           ┌──────────┼──────────┐
           │          │          │
      [Search]   [Filter]   [Sort]
           │          │          │
           └──────────┼──────────┘
                      │
            [Product Detail]
                      │
              [Add to Cart]
                      │
               [View Cart]
                      |
         ┌────────────┼────────────┐
         │            │            │
    [Update]      [Remove]    [Continue]
         │            │            │
         └────────────┼────────────┘
                      │
                 [Checkout]
            (Shipping Form)
                      │
                 [Payment]
              (Stripe Card)
                      │
              [Success Page]
                      │
         ┌────────────┴────────────┐
         │                         │
   [View Order]              [Profile]
         │                         │
    [Details]              [Order History]
         │                         │
         └────────────┬────────────┘
                      │
                    [END]
```

---

## ✅ Complete Feature Checklist

**User Authentication:**
- [x] User registration with validation
- [x] User login
- [x] User logout
- [x] Password strength validation
- [x] Email uniqueness check
- [x] Auto-login after registration
- [x] Session management

**Product Browsing:**
- [x] View all products
- [x] Filter by category
- [x] Search products
- [x] Sort products (price, name, date)
- [x] Pagination
- [x] Product detail view
- [x] Related products
- [x] Stock availability display

**Shopping Cart:**
- [x] Add to cart
- [x] Update quantities
- [x] Remove items
- [x] Clear cart
- [x] Cart count in navbar
- [x] Session persistence
- [x] Stock validation

**Checkout:**
- [x] Shipping form
- [x] Form validation
- [x] Order creation
- [x] Order summary display
- [x] Login requirement check

**Payment:**
- [x] Stripe integration
- [x] Test card support
- [x] Payment processing
- [x] Error handling
- [x] Success confirmation
- [x] Order status update

**Order Management:**
- [x] Order confirmation page
- [x] Order detail view
- [x] Order history
- [x] Order tracking
- [x] Email notification (console)

---

## 🚀 Quick Test Script

Run through this in 5 minutes:

```
1. Register: john_test / test@mail.com / Test123!
2. Click any featured product on homepage
3. Click "Add to Cart"
4. View cart, click "Proceed to Checkout"
5. Fill address: 123 Test St, NY, 10001
6. Continue to payment
7. Card: 4242 4242 4242 4242, 12/25, 123
8. Pay
9. Success! ✓
10. View order in Profile → Order History
```

---

**Complete user workflow with login, cart, checkout, and payment is fully functional! 🎉**
