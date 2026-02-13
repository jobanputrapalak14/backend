from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from .models import Profile
from .serializers import ProfileSerializer
from .serializers import RegisterSerializer


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            return Response({
                "message": "User registered successfully",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                }
            }, status=status.HTTP_201_CREATED)

        return Response({
            "error": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user is None:
            return Response({
                "error": "Invalid credentials"
            }, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        }, status=status.HTTP_200_OK)
    

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.profile
        serializer = ProfileSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UpdateAvatarView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request):
        avatar = request.data.get("avatar")

        if not isinstance(avatar, int) or avatar < 1 or avatar > 6:
            return Response(
                {"error": "Avatar must be between 1 and 6"},
                status=status.HTTP_400_BAD_REQUEST
            )

        profile = request.user.profile
        profile.avatar = avatar
        profile.save()

        return Response(
            {"message": "Avatar updated successfully"},
            status=status.HTTP_200_OK
        )


class UpdateBioView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request):
        bio = request.data.get("bio", "")

        if len(bio) > 150:
            return Response(
                {"error": "Bio cannot exceed 150 characters"},
                status=status.HTTP_400_BAD_REQUEST
            )

        profile = request.user.profile
        profile.bio = bio
        profile.save()

        return Response(
            {"message": "Bio updated successfully"},
            status=status.HTTP_200_OK
        )