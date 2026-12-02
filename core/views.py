from django.http import HttpResponse
from rest_framework.views import  APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Job, User
from .serializers import JobSerializer, UserSerializer
from .services import create_job

def home(request):
    return HttpResponse("Hello Zecpath Backend")

# API 1: get all jobs
class JobListAPI(APIView):
    def get(self, request):
        jobs = Job.objects.all()
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



# API 2: create a new job
class JobCreateAPI(APIView):
    def post(self, request):
        serializer = JobSerializer(data=request.data)

        if serializer.is_valid():
            job = create_job(serializer.validated_data)

            response_serializer = JobSerializer(job)

            return Response(
                response_serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

# API 3: test the user API
class UserTestAPI(APIView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response({
            "message" : "user API is working",
            "user" : serializer.data
        },
        status=status.HTTP_200_OK)