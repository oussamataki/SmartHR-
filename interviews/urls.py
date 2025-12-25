from django.urls import path
from . import views

urlpatterns = [
    path('schedule/', views.schedule_interview, name='schedule_interview'),
    path('calendar/', views.calendar_view, name='calendar_view'),
    path('list/', views.interview_list, name='interview_list'),
    path('delete/<int:pk>/', views.delete_interview, name='delete_interview'),
    path('api/events/', views.get_events, name='get_events'),
]
