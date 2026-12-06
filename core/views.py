from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from .models import User, Report
from .serializers import UserSerializer, ReportSerializer

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        user = User.objects.create()
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

class MyReportsView(APIView):
    """Возвращает все отчёты текущего пользователя"""
    def get(self, request):
        reports = Report.objects.filter(user=request.user)
        serializer = ReportSerializer(reports, many=True)
        return Response(serializer.data)

class ReportCreateView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        point_id = request.data.get('point_id')
        if not point_id:
            return Response({'error': 'point_id is required'}, status=400)

        if Report.objects.filter(user=request.user, point_id=point_id).exists():
            return Response({'error': 'Отчёт по этой точке уже отправлен'}, status=400)

        serializer = ReportSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)