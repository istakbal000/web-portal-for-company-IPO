from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Web URLs
    path('', views.home, name='home'),
    path('ipo/<int:pk>/', views.ipo_detail, name='ipo_detail'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('public-dashboard/', views.public_dashboard, name='public_dashboard'),
    
    # Authentication URLs
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('register/', views.register, name='register'),
    
    # API URLs
    path('api/ipo/', views.IPOListAPIView.as_view(), name='ipo-list'),
    path('api/ipo/<int:pk>/', views.IPODetailAPIView.as_view(), name='ipo-detail'),
    path('api/stats/', views.ipo_stats, name='ipo-stats'),
]