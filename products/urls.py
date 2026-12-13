from django.urls import path

from . import views

app_name = "products"

urlpatterns = [
    path("", views.product_list, name="list"),  # products:list
    path("<int:id>/", views.product_detail, name="details"),  # products:details
]

# app_name:url_name
