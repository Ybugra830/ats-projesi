from django.contrib import admin
from django.urls import path
from core import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Ana Sayfa ve Silme
    path('', views.index, name='index'),
    path('sil/<int:id>/', views.sil, name='sil'),
    
    # GİRİŞ - ÇIKIŞ - KAYIT (Bunlar olmadan çalışmaz)
    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
]