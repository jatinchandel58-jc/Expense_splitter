from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

from .serializers import RegisterSerializer, LoginSerializer, UserSerializer, LogoutSerializer, ChangePasswordSerializer, ProfileSerializer

from .models import User

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
                "Message": "Register Completed",
                "Data": serializer.data
            })

class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            email = serializer.validated_data["email"]
            password = serializer.validated_data["password"]

            user = authenticate(
                request,
                email=email,
                password=password
            )
            if user is None:
                return Response({
                    "Message": "Invlid password or Username",
                },
                status=status.HTTP_401_UNAUTHORIZED
                )
            if not user.is_active:
                return Response({
                    "Message": "User is Inactive"
                },
                status=status.HTTP_400_BAD_REQUEST)
            
            token = RefreshToken.for_user(user)
            user_data = UserSerializer(user)

            return Response({
                "Message": "Login Successfully",
                "Data": user_data.data,
                "access_token": str(token.access_token),
                "refresh_token": str(token)
            })

class LogoutView(APIView):
    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        try:

            if serializer.is_valid(raise_exception=True):
                refresh = serializer.validated_data["refresh"]

                token = RefreshToken(refresh)
                token.blacklist()
                return Response(
                    {"message": "You logged out successfully."},
                    status=status.HTTP_200_OK
                )
        except TokenError:
            return Response(
                {
                    "message": "Refresh token is invalid or has been blacklisted."
                },
                status=status.HTTP_400_BAD_REQUEST,
            ) 

class RefreshTokenView(APIView):
    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        try:
            if serializer.is_valid(raise_exception=True):
                refresh = serializer.validated_data["refresh"]
                new_token = RefreshToken(refresh)
                return Response({
                    "Message": "Update Token Successfully",
                    "Token": str(new_token.access_token)
                })
        except TokenError:
            return Response(
                {
                    "message": "Refresh token is invalid or has been blacklisted."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            old_password = serializer.validated_data['old_password']
            new_password = serializer.validated_data['new_password']

            if not self.request.user.check_password(old_password):
                return Response({
                    "Message": "Your Password is Invalid"
                })
            if old_password == new_password:
                return Response({
                    "Message": "Password is same"
                })
            self.request.user.set_password(new_password)
            self.request.user.save()
            return Response({
                "Message": "Password Change Successfully",
            })

class ProfileView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request): 
        serializer = ProfileSerializer(request.user)
        return Response({
            "Message": "Your Profile",
            "Data": serializer.data
        })

    def put(self, request):
        serializer = ProfileSerializer(request.user, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            "Message": "Update Successfully",
            "Data": serializer.data
        })

    def patch(self, request):
        serializer = ProfileSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            "Message": "Update Successfully",
            "Data" : serializer.data
        })