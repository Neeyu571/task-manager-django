from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('tasks/', views.task_list),
    path('tasks/<int:id>/', views.task_detail),
    path('complete/<int:id>/', views.complete_task, name='complete'),
    path('delete/<int:id>/', views.delete_task, name='delete'),
    path('update/<int:id>/', views.update_task, name='update'),
]