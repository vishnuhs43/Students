from django.urls import path

from .views import StudentListCreateView, StudentRetrieveUpdateDestroyView

urlpatterns = [
    path('students/', StudentListCreateView.as_view()),

    path('students/<int:id>/',StudentRetrieveUpdateDestroyView.as_view()),
]
