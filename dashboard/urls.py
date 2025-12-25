from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='dashboard'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('ds-lab/', views.data_science_view, name='ds_lab'), # New DS Route
]
