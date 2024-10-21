from django.urls import path
from . import views

# Add URLConf
urlpatterns = [
    path('', views.home, name='home'),
]