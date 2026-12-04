from django.urls import path
from .views import (
    ClientListView, TrainerDetailView, ClientCreateView,
    ClientUpdateView, ClientDeleteView,
)

app_name = 'fitness'

urlpatterns = [
    path('', ClientListView.as_view(), name='client_list'),
    path('clients/create/', ClientCreateView.as_view(), name='client_create'),
    path('clients/<int:pk>/edit/', ClientUpdateView.as_view(), name='client_update'),
    path('clients/<int:pk>/delete/', ClientDeleteView.as_view(), name='client_delete'),
    path('trainers/<int:pk>/', TrainerDetailView.as_view(), name='trainer_detail'),
]