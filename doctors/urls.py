from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list_create, name='doctor_list_create'),  # GET (list) and POST (create)
    path('<int:doctor_id>/', views.doctor_detail, name='doctor_detail'),  # GET, PUT, DELETE
]
