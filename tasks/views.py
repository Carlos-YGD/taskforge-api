"""from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import connections
from django.db.utils import OperationalError
from tasks.models import Task
from tasks.serializers import TaskSerializer

@api_view(["GET"])
def task_list(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def health(request):
    db_conn = connections["default"]
    try:
        db_conn.cursor()  # try opening a connection
        db_status = "ok"
    except OperationalError:
        db_status = "unavailable"
    return Response({
        "status": "ok",
        "database": db_status,
    })


@api_view(['GET'])
def task_list(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)"""

# Create your views here.
from rest_framework import viewsets
from tasks.models import Task
from tasks.serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
