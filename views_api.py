from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .serializers import UserSerializer


class UserDetailAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class LoginAPI(APIView):
    permission_classes = []  # No login required

    def post(self, request):

        # DEBUG PRINTS
        print("==== LOGIN API CALLED ====")
        print("REQUEST DATA:", request.data)

        username = request.data.get("username")
        password = request.data.get("password")

        # DEBUG PRINTS
        print("USERNAME:", username)
        print("PASSWORD:", password)

        user = authenticate(username=username, password=password)

        if user is None:
            print("AUTH FAILED")
            return Response(
                {"error": "Invalid username or password"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Generate or fetch token
        token, created = Token.objects.get_or_create(user=user)

        serializer = UserSerializer(user)

        print("AUTH SUCCESS, USER:", user.username)
        print("ROLE:", user.profile.role)
        print("TOKEN:", token.key)

        return Response({
            "message": "Login successful",
            "token": token.key,
            "role": user.profile.role,
            "user": serializer.data
        })
