from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as django_login, logout as django_logout
from .models import Order, ContactMessage, UserProfile, Product
import json
import random
from django.core.mail import send_mail
from django.conf import settings

# --- USER APIs ---

def _require_auth(request):
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'message': 'Authentication required'}, status=401)
    return None

# 1. User Login -> Authenticate User
@csrf_exempt
def user_login(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email', '')
            password = data.get('password', '')
            
            # Authenticate user
            user = authenticate(username=email, password=password)
            if user is not None:
                django_login(request, user)
                return JsonResponse({
                    'success': True,
                    'message': 'Login successful',
                    'user': {
                        'id': user.id,
                        'email': user.email,
                        'first_name': user.first_name,
                        'last_name': user.last_name,
                        'username': user.username
                    }
                })
            else:
                return JsonResponse({'success': False, 'message': 'Invalid email or password'}, status=401)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

@csrf_exempt
def user_logout(request):
    if request.method == 'POST':
        django_logout(request)
        return JsonResponse({'success': True, 'message': 'Logged out'})
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

def user_me(request):
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'user': None}, status=401)
    u = request.user
    return JsonResponse({
        'success': True,
        'user': {
            'id': u.id,
            'email': u.email,
            'first_name': u.first_name,
            'last_name': u.last_name,
            'username': u.username,
        }
    })

# 2. User Signup -> Save to Database
@csrf_exempt
def user_signup(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            # Check if user already exists
            if User.objects.filter(email=data['email']).exists():
                return JsonResponse({'success': False, 'message': 'Email already registered'}, status=400)
            
            # Create User
            user = User.objects.create_user(
                username=data['email'],
                email=data['email'],
                password=data['password'],
                first_name=data.get('firstName', ''),
                last_name=data.get('lastName', '')
            )
            
            # Create Profile
            UserProfile.objects.create(
                user=user,
                phone=data.get('phone', ''),
                address=data.get('address', '')
            )
            
            return JsonResponse({'success': True, 'message': 'Account created successfully'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 3. Admin Login -> Authenticate Admin
@csrf_exempt
def admin_login(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            password = data.get('password', '')
            
            # Check admin password
            if password == getattr(settings, "ADMIN_PANEL_PASSWORD", "raza098"):
                return JsonResponse({
                    'success': True,
                    'message': 'Admin login successful'
                })
            else:
                return JsonResponse({'success': False, 'message': 'Invalid admin password'}, status=401)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 4. Contact Form -> Save Message to Database
@csrf_exempt
def submit_contact(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            ContactMessage.objects.create(
                name=data['name'],
                email=data['email'],
                subject=data.get('subject', 'No Subject'),
                message=data['message']
            )
            return JsonResponse({'success': True, 'message': 'Message sent successfully'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 5. Place Order -> Save Order to Database
@csrf_exempt
def place_order(request):
    if request.method == 'POST':
        auth_err = _require_auth(request)
        if auth_err:
            return auth_err
        try:
            data = json.loads(request.body)
            
            # Generate unique Order ID
            while True:
                order_id = str(random.randint(100000, 999999))
                if not Order.objects.filter(order_id=order_id).exists():
                    break
            
            # Use authenticated user info (more secure)
            customer_name = f"{request.user.first_name} {request.user.last_name}".strip() or data.get('customer_name', '').strip()
            email = request.user.email or data.get('email')

            # Save Order
            order = Order.objects.create(
                order_id=order_id,
                customer_name=customer_name,
                email=email,
                phone=data['phone'],
                address=f"{data.get('address', '')}, {data.get('city', '')}, {data.get('state', '')} - {data.get('pincode', '')}",
                items=data['items'],  # List of products
                total=data['total'],
                payment_method=data.get('payment', 'cod')
            )
            
            # Update product stock
            for item in data['items']:
                try:
                    product = Product.objects.get(id=item['id'])
                    product.stock -= item.get('quantity', 1)
                    if product.stock < 0:
                        product.stock = 0
                    product.save()
                except Product.DoesNotExist:
                    pass
            
            # Send email notification (if configured)
            try:
                send_mail(
                    f'Order #{order.order_id} Confirmed - RS Shoes',
                    f'Hi {order.customer_name},\n\nYour order has been placed successfully!\n\nOrder ID: #{order.order_id}\nTotal: Rs. {order.total}\nPayment Method: {order.get_payment_method_display()}\n\nThank you for shopping with RS Shoes!',
                    settings.DEFAULT_FROM_EMAIL,
                    [order.email],
                    fail_silently=True,
                )
            except:
                pass  # Email sending failed, but order is saved
            
            return JsonResponse({'success': True, 'order_id': order_id, 'message': 'Order placed successfully'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 4. Get Products
def get_products(request):
    try:
        products = Product.objects.all()
        category = request.GET.get('category', '')
        featured = request.GET.get('featured', '')
        
        if category:
            products = products.filter(category=category)
        if featured == 'true':
            products = products.filter(featured=True)
        
        products_list = []
        for product in products:
            products_list.append({
                'id': product.id,
                'name': product.name,
                'price': product.price,
                'original_price': product.original_price,
                'category': product.category,
                'image': product.image,
                'description': product.description,
                'sizes': product.sizes,
                'colors': product.colors,
                'featured': product.featured,
                'stock': product.stock,
                'rating': product.rating,
                'reviews': product.reviews,
            })
        
        return JsonResponse({'success': True, 'products': products_list})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 5. Get Product Detail
def get_product_detail(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        return JsonResponse({
            'success': True,
            'product': {
                'id': product.id,
                'name': product.name,
                'price': product.price,
                'original_price': product.original_price,
                'category': product.category,
                'image': product.image,
                'description': product.description,
                'sizes': product.sizes,
                'colors': product.colors,
                'featured': product.featured,
                'stock': product.stock,
                'rating': product.rating,
                'reviews': product.reviews,
            }
        })
    except Product.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Product not found'}, status=404)
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# --- ADMIN APIs ---

# 1. Get all Users
def admin_get_users(request):
    try:
        users = User.objects.all().values('id', 'first_name', 'last_name', 'email', 'date_joined')
        users_list = []
        for user in users:
            try:
                profile = UserProfile.objects.get(user_id=user['id'])
                users_list.append({
                    **user,
                    'phone': profile.phone,
                    'address': profile.address,
                })
            except UserProfile.DoesNotExist:
                users_list.append({
                    **user,
                    'phone': '',
                    'address': '',
                })
        return JsonResponse({'success': True, 'users': users_list})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 2. Get all Orders
def admin_get_orders(request):
    try:
        orders = Order.objects.all().values(
            'id', 'order_id', 'customer_name', 'email', 'phone', 
            'total', 'status', 'payment_method', 'items', 'created_at'
        )
        return JsonResponse({'success': True, 'orders': list(orders)})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 3. Get all Contact Messages
def admin_get_messages(request):
    try:
        msgs = ContactMessage.objects.all().values(
            'id', 'name', 'email', 'subject', 'message', 'created_at', 'is_read'
        )
        return JsonResponse({'success': True, 'messages': list(msgs)})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 4. Update Order Status & Send Email
@csrf_exempt
def admin_update_order(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            order = Order.objects.get(order_id=data['order_id'])
            order.status = data['status']
            order.save()
            
            # Send Email Notification to User
            try:
                send_mail(
                    f'Order #{order.order_id} Status Updated - RS Shoes',
                    f'Hi {order.customer_name},\n\nYour order status has been updated to: {order.get_status_display()}\n\nOrder ID: #{order.order_id}\n\nThank you for shopping with RS Shoes!',
                    settings.DEFAULT_FROM_EMAIL,
                    [order.email],
                    fail_silently=True,
                )
            except:
                pass
            
            return JsonResponse({'success': True, 'message': 'Order status updated'})
        except Order.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Order not found'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 5. Get all Products (Admin)
def admin_get_products(request):
    try:
        products = Product.objects.all()
        products_list = []
        for product in products:
            products_list.append({
                'id': product.id,
                'name': product.name,
                'price': product.price,
                'original_price': product.original_price,
                'category': product.category,
                'image': product.image,
                'description': product.description,
                'sizes': product.sizes,
                'colors': product.colors,
                'featured': product.featured,
                'stock': product.stock,
                'rating': product.rating,
                'reviews': product.reviews,
                'created_at': product.created_at.isoformat(),
            })
        return JsonResponse({'success': True, 'products': products_list})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 6. Add Product (Admin)
@csrf_exempt
def admin_add_product(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            product = Product.objects.create(
                name=data['name'],
                price=data['price'],
                original_price=data.get('originalPrice'),
                category=data['category'],
                image=data['image'],
                description=data.get('description', ''),
                sizes=data.get('sizes', []),
                colors=data.get('colors', []),
                featured=data.get('featured', False),
                stock=data.get('stock', 0),
                rating=data.get('rating', 4.5),
                reviews=data.get('reviews', 0),
            )
            return JsonResponse({'success': True, 'message': 'Product added', 'product_id': product.id})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 7. Update Product (Admin)
@csrf_exempt
def admin_update_product(request, product_id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            product = Product.objects.get(id=product_id)
            product.name = data.get('name', product.name)
            product.price = data.get('price', product.price)
            product.original_price = data.get('originalPrice', product.original_price)
            product.category = data.get('category', product.category)
            product.image = data.get('image', product.image)
            product.description = data.get('description', product.description)
            product.sizes = data.get('sizes', product.sizes)
            product.colors = data.get('colors', product.colors)
            product.featured = data.get('featured', product.featured)
            product.stock = data.get('stock', product.stock)
            product.rating = data.get('rating', product.rating)
            product.reviews = data.get('reviews', product.reviews)
            product.save()
            return JsonResponse({'success': True, 'message': 'Product updated'})
        except Product.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Product not found'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

# 8. Delete Product (Admin)
@csrf_exempt
def admin_delete_product(request, product_id):
    if request.method == 'DELETE':
        try:
            product = Product.objects.get(id=product_id)
            product.delete()
            return JsonResponse({'success': True, 'message': 'Product deleted'})
        except Product.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Product not found'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)
