from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def hello_world(request):
    return Response({
        "message":"Hello world",
        "status":"success"
    })

@api_view(['GET'])
def student_list(request):
    
    students = [
        {
            "id": 1,
            "name": "Rohit",
            "course": "Python Full Stack",
            "age": 25
        },
        {
            "id": 2,
            "name": "Amit",
            "course": "React JS",
            "age": 24
        },
        {
            "id": 3,
            "name": "Sneha",
            "course": "Django",
            "age": 23
        }
    ]

    return Response(students)