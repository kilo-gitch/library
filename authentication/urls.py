from django.urls import path
from . import views



urlpatterns = [
path('login', views.login_user, name='login'),
path('register', views.register, name='register'),
path('logout', views.logout_user, name='logout'),
path('forgot-password/', views.forgot_password, name='forgot_password'),
path("resend-activation/", views.resend_activation, name="resend-activation"),
path('password-reset/<uidb64>/<token>/', views.password_reset_confirm, name='password_reset_confirm'),
path('activate-user/<uidb64>/<token>/', views.activate_user, name='activate')

    
]