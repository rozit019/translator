from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('translate_ajax/', views.translate_ajax, name='translate_ajax'),
    path('convert_ajax/', views.convert_ajax, name='convert_ajax'),
    path('speak/', views.speak, name='speak'),
]
