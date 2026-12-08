from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse


def student_list(request):

    return JsonResponse({
        'message': 'Welcome to Student Management System',
        'status': 'success'
    })



from django.http import JsonResponse


def student_list(request):
    return JsonResponse({
        'message': 'Welcome to Student Management System',
        'status': 'success'
    })

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status

# from .models import Student
# from .serializers import StudentSerializer


# @api_view(['GET'])
# def student_list(request):

#     students = Student.objects.all()

#     serializer = StudentSerializer(students, many=True)

#     return Response(serializer.data, status=status.HTTP_200_OK)







from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializers import StudentSerializer


@api_view(['GET', 'POST'])
def student_list(request):

    # GET API - Fetch all students
    if request.method == 'GET':

        students = Student.objects.all()

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    # POST API - Create a new student
    elif request.method == 'POST':

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )









from django.shortcuts import get_object_or_404

@api_view(['PUT'])
def student_detail(request, pk):

    # Find student using database ID
    student = get_object_or_404(Student, pk=pk)

    # Validate updated data
    serializer = StudentSerializer(
        student,
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
