"""
URL configuration for tasks app.
"""
from django.urls import path
from . import views

urlpatterns = [
    # Template views
    path('', views.task_list_view, name='task_list'),
    path('add/', views.add_task_view, name='add_task'),
    
    # API endpoints
    path('api/tasks/', views.task_list_api, name='task_list_api'),
    path('api/tasks/<int:task_id>/', views.task_detail_api, name='task_detail_api'),
]

