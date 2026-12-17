from django.urls import path
from . import views

urlpatterns = [
    path('hello/',views.hello_world,name="hello-world"),
    path('students/',views.student_list,name="student-list")
]



