from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),               # /products/
    path('<int:pk>/', views.product_detail, name='product_detail'),  # /products/1/
    path('<int:product_id>/appoint/', views.create_appointment, name='create_appointment'),
    path('appointment/<int:appointment_id>/pay/', views.payment_view, name='payment_view'),
    path('panel/', views.panel, name='panel'),                       # /products/panel/  (user dashboard)
]
