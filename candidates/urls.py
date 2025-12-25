from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_cv, name='upload_cv'),
    path('', views.candidate_list, name='candidate_list'),
    path('delete/<int:pk>/', views.delete_candidate, name='delete_candidate'),
    path('favorite/<int:pk>/', views.toggle_favorite, name='toggle_favorite'),
]
