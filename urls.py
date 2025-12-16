from django.urls import path
from . import views
from .views_api import LoginAPI, UserDetailAPI
from django.shortcuts import redirect

def root_redirect(request):
    return redirect('login')

urlpatterns = [
    # 🔹 ROOT URL → redirect to login
    path('', root_redirect, name='root'),

    # Django pages
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('employee_dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('teamlead_dashboard/', views.teamlead_dashboard, name='teamlead_dashboard'),

    # API endpoints (React)
    path('api/login/', LoginAPI.as_view(), name='login_api'),
    path('api/user/', UserDetailAPI.as_view(), name='user_api'),
]
