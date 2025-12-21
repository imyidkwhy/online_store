from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("product/add/", views.add_product, name="add_product"),
    path("product/<str:slug>/", views.single_product, name="single_product"),
    path('buy/<int:pk>/', views.buy_product, name='buy_product'),
]
