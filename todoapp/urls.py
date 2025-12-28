from django.urls import path
from . import views
urlpatterns = [
    path('', views.main, name='main'),
    path('home/',views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('service/', views.service, name='service'),
    path('add_task/', views.add_task, name='add_task'),
    path('delete_task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('created_at/',views.created_at, name='created_at'),
    path('edit_task/<int:task_id>/', views.edit_task, name='edit_task'),
    path('toggle_task/<int:task_id>/', views.toggle_task, name='toggle_task'),
]
