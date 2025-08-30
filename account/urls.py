app_name = "account" 

from django.urls import path
from . import views

urlpatterns = [
    path('login', views.check_phonenumber, name='login_page'),
    path('confirm_code', views.confirm_account, name="confirm_code"),
    path('complete_account', views.create_account, name="complete_account"),
    path('complete-login', views.completelogin, name="completelogin"),
    path('logout', views.logout_view, name="logout")
]
