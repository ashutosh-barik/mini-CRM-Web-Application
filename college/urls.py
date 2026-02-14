from django.contrib import admin
from django.urls import path
from NIT import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login.html', views.login_view, name='login'),
    path('signup.html', views.signup_view, name='signup'),
]
