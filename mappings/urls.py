from django.urls import path
from . import views

urlpatterns = [
    path('', views.mapping_list_create, name='mapping_list_create'),  # GET (list) and POST (create)
    path('<int:id>/', views.mapping_detail, name='mapping_detail'),  # GET (patient doctors) and DELETE
]
