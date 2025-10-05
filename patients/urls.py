from django.urls import path
from . import views

urlpatterns = [
    path('', views.patient_list_create, name='patient_list_create'),  # GET (list) and POST (create)
    path('<int:patient_id>/', views.patient_detail, name='patient_detail'),  # GET, PUT, DELETE
]