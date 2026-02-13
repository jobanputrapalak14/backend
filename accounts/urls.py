from django.urls import path
from .views import RegisterView, LoginView, ProfileView, UpdateAvatarView, UpdateBioView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', ProfileView.as_view()),
    path('profile/avatar/', UpdateAvatarView.as_view()),
    path('profile/bio/', UpdateBioView.as_view()),
]