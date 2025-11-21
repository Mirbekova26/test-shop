from pyexpat.errors import messages

from rest_framework import  generics,permissions,status
from  rest_framework.response import Response
from django.contrib.auth import get_user_model
from  .serializers import  RegisterSerializer
User = get_user_model()

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        super().create(request, *args, **kwargs)
        return  Response({"message": "Пользователь создан! "}, status=201)
