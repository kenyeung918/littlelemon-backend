from django.urls import path
from .views import index
from . import views

urlpatterns = [    
    path('',index, name='index'),
    path('menu', views.MenuItemView.as_view()),
    path('menu/<int:pk>', views.SingleMenuItemView.as_view()),
]