# RS Shoes - Complete Backend Setup Guide

## ✅ What Has Been Created

1. **Django Backend Structure**
   - `backend/` - Main Django project folder
   - `shop/` - Django app for shop functionality
   - Complete models, views, URLs, and admin configuration

2. **Database Models**
   - **Product** - Store product information
   - **Order** - Store customer orders
   - **ContactMessage** - Store contact form messages
   - **UserProfile** - Extended user profile information

3. **API Endpoints**
   - User registration, contact form, order placement
   - Admin APIs for managing products, orders, messages, and users

4. **Django Admin Panel**
   - Full admin interface at `/admin/`
   - Manage all products, orders, messages, and users
   - All data saved in database (SQLite)

## 🚀 Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create Database & Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Admin User
```bash
python manage.py createsuperuser
```
Enter username, email, and password when prompted.

### Step 4: Start Server
```bash
python manage.py runserver
```

### Step 5: Access Admin Panel
Open browser: `http://127.0.0.1:8000/admin/`
Login with your superuser credentials.

## 📋 API Endpoints

### User APIs
- `POST /api/signup/` - User registration
- `POST /api/contact/` - Submit contact form
- `POST /api/place-order/` - Place an order
- `GET /api/products/` - Get all products
- `GET /api/products/<id>/` - Get product details

### Admin APIs
- `GET /api/admin/users/` - Get all users
- `GET /api/admin/orders/` - Get all orders
- `GET /api/admin/messages/` - Get all messages
- `POST /api/admin/update-order/` - Update order status
- `GET /api/admin/products/` - Get all products
- `POST /api/admin/products/add/` - Add new product
- `POST /api/admin/products/<id>/update/` - Update product
- `DELETE /api/admin/products/<id>/delete/` - Delete product

## 🎯 Frontend Integration

The frontend (`index.html`) has been updated to:
- ✅ Call backend APIs for signup, contact, and checkout
- ✅ Save all data to database instead of localStorage
- ✅ API_URL is set to `http://127.0.0.1:8000/api`

## 📊 Admin Panel Features

1. **Products Management**
   - Add, edit, delete products
   - Manage stock, prices, categories
   - Set featured products

2. **Orders Management**
   - View all orders
   - Update order status (pending, confirmed, shipped, delivered, cancelled)
   - See customer details and order items

3. **Messages Management**
   - View all contact form messages
   - Mark messages as read/unread

4. **Users Management**
   - View all registered users
   - See user profiles with phone and address

## 🔧 Configuration

### Database
- Default: SQLite (`db.sqlite3`)
- All data persists in database
- Can be changed to PostgreSQL/MySQL in `backend/settings.py`

### CORS
- Enabled for development
- Allows frontend to access API
- Configured in `backend/settings.py`

### Email
- Console backend by default (emails print to console)
- To enable real emails, update email settings in `backend/settings.py`

## 📝 Notes

- All form submissions now save to database
- Admin panel accessible at `/admin/`
- Frontend admin panel can fetch data from backend APIs
- Stock is automatically updated when orders are placed
- Order IDs are auto-generated (6-digit numbers)

## 🐛 Troubleshooting

1. **Import Error**: Make sure you're in the project root directory
2. **Migration Error**: Run `python manage.py makemigrations` then `python manage.py migrate`
3. **CORS Error**: Check that `django-cors-headers` is installed
4. **Admin Not Accessible**: Make sure you created a superuser

## 📞 Support

If you encounter any issues:
1. Check Django server logs
2. Verify all dependencies are installed
3. Ensure database migrations are applied
4. Check API_URL in index.html matches your server address
