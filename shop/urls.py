from django.urls import path
from . import views

urlpatterns = [
    # User APIs
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),
    path('me/', views.user_me, name='user_me'),
    path('signup/', views.user_signup, name='user_signup'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('contact/', views.submit_contact, name='submit_contact'),
    path('place-order/', views.place_order, name='place_order'),
    
    # Product APIs
    path('products/', views.get_products, name='get_products'),
    path('products/<int:product_id>/', views.get_product_detail, name='get_product_detail'),
    
    # Admin APIs
    path('admin/users/', views.admin_get_users, name='admin_get_users'),
    path('admin/orders/', views.admin_get_orders, name='admin_get_orders'),
    path('admin/messages/', views.admin_get_messages, name='admin_get_messages'),
    path('admin/update-order/', views.admin_update_order, name='admin_update_order'),
    path('admin/products/', views.admin_get_products, name='admin_get_products'),
    path('admin/products/add/', views.admin_add_product, name='admin_add_product'),
    path('admin/products/<int:product_id>/update/', views.admin_update_product, name='admin_update_product'),
    path('admin/products/<int:product_id>/delete/', views.admin_delete_product, name='admin_delete_product'),
]
