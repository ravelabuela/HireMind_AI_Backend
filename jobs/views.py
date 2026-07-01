from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer


class CreateJobView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        data = request.data.copy()

        data['hr'] = request.user.id

        serializer = JobSerializer(data=data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "Job Created Successfully"
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors)


class JobListView(APIView):

    def get(self, request):

        jobs = Job.objects.all().order_by('-created_at')

        location = request.GET.get('location')

        job_type = request.GET.get('job_type')

        search = request.GET.get('search')

        if location:
            jobs = jobs.filter(location__icontains=location)

        if job_type:
            jobs = jobs.filter(job_type=job_type)

        if search:
            jobs = jobs.filter(title__icontains=search)

        serializer = JobSerializer(jobs, many=True)

        return Response(serializer.data)
    
class ApplyJobView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, job_id):

        try:
            job = Job.objects.get(id=job_id)

        except Job.DoesNotExist:
            return Response(
                {
                    "error": "Job not found"
                },
                status=404
            )

        data = request.data.copy()

        data['candidate'] = request.user.id

        data['job'] = job.id

        serializer = ApplicationSerializer(data=data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "Applied Successfully"
                },
                status=201
            )

        return Response(serializer.errors, status=400)

class MyApplicationsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        applications = Application.objects.filter(
            candidate=request.user
        ).order_by('-applied_at')

        serializer = ApplicationSerializer(
            applications,
            many=True
        )

        return Response(serializer.data)

class MyJobsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        jobs = Job.objects.filter(
            hr=request.user
        ).order_by('-created_at')

        serializer = JobSerializer(
            jobs,
            many=True
        )

        return Response(serializer.data)

class UpdateJobView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request, job_id):

        try:
            job = Job.objects.get(
                id=job_id,
                hr=request.user
            )

        except Job.DoesNotExist:

            return Response(
                {
                    "error": "Job not found"
                },
                status=404
            )

        serializer = JobSerializer(
            job,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "Job Updated Successfully",
                    "data": serializer.data
                }
            )

        return Response(serializer.errors, status=400)
    
class DeleteJobView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, job_id):

        try:
            job = Job.objects.get(
                id=job_id,
                hr=request.user
            )

        except Job.DoesNotExist:

            return Response(
                {
                    "error": "Job not found"
                },
                status=404
            )

        job.delete()

        return Response(
            {
                "message": "Job Deleted Successfully"
            },
            status=200
        )