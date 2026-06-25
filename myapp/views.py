from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from .serializers import *
from .models import *
from rest_framework import status
from rest_framework.response import Response


class user_view(APIView):
    parser_classes = [MultiPartParser, FormParser]  # needed to accept image uploads

    def get(self, request, id=None, name=None):
        if id:
            try:
                uid = user.objects.get(id=id)
                user_seri = user_serializers(uid)
                return Response({"status": "success", "data": user_seri.data})
            except user.DoesNotExist:
                return Response({"status": "error", "error": "no id data found"}, status=status.HTTP_404_NOT_FOUND)

        elif name:
            try:
                uid = user.objects.get(name=name)
                user_seri = user_serializers(uid)
                return Response({"status": "success", "data": user_seri.data})
            except user.DoesNotExist:
                return Response({"status": "error", "error": "no name data found"}, status=status.HTTP_404_NOT_FOUND)

        else:
            uid = user.objects.all().order_by('-id')
            user_seri = user_serializers(uid, many=True)
            return Response({"status": "success", "data": user_seri.data})

    def post(self, request, id=None):
        user_seri = user_serializers(data=request.data)
        if user_seri.is_valid():
            user_seri.save()
            return Response({"status": "success", "data": user_seri.data})
        else:
            return Response({"status": "error", "error": user_seri.errors}, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, id=None):
        if not id:
            return Response({"status": "error", "error": "id is required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            instance = user.objects.get(id=id)
        except user.DoesNotExist:
            return Response({"status": "error", "error": "no id data found"}, status=status.HTTP_404_NOT_FOUND)

        user_seri = user_serializers(instance, data=request.data, partial=True)
        if user_seri.is_valid():
            user_seri.save()
            return Response({"status": "success", "data": user_seri.data})
        else:
            return Response({"status": "error", "error": user_seri.errors}, status=status.HTTP_400_BAD_REQUEST)

    # alias patch to the same logic as put, since both should allow partial updates
    def patch(self, request, id=None):
        return self.put(request, id)

    def delete(self, request, id=None):
        if not id:
            return Response({"status": "error", "error": "id is required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            instance = user.objects.get(id=id)
        except user.DoesNotExist:
            return Response({"status": "error", "error": "no id data found"}, status=status.HTTP_404_NOT_FOUND)

        instance.delete()
        return Response({"status": "success", "message": "deleted successfully"})