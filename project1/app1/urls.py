from django.urls import path
from .views import TaskListCreateAPIView,TaskDetailAPIView

urlpatterns =[
    path('todo/',TaskListCreateAPIView.as_view(),name="task_list_create"),
    path('todo/<int:pk>',TaskDetailAPIView.as_view(),name="task_view")
]