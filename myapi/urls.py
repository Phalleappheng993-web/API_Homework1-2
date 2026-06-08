from django.urls import path
from .views import ItemListAPIView

urlpatterns = [
    path('items/', ItemListAPIView.as_view(), name='item-list'),
]