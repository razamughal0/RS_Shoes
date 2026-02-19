# RS Shoes - Django Backend Setup Guide

## Installation Steps

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Enter username, email, and password when prompted.

### 4. Run Development Server
```bash
python manage.py runserver
```

The server will run on `http://127.0.0.1:8000`

## Admin Panel Access

1. Go to: `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials
3. You can manage:
   - **Products**: Add, edit, delete products
   - **Orders**: View and update order status
   - **Contact Messages**: View customer messages
   - **Users**: Manage user accounts

## API Endpoints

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

## Frontend Integration

Update the `API_URL` in `index.html`:
```javascript
const API_URL = "http://127.0.0.1:8000/api";
```

## Database

The project uses SQLite by default (db.sqlite3). All data is saved in the database and accessible through:
1. Django Admin Panel (`/admin/`)
2. API endpoints (`/api/`)

## Notes

- CORS is enabled for development (allows frontend to access API)
- Email notifications are configured but use console backend by default
- Change `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` in `backend/settings.py` for real email sending
