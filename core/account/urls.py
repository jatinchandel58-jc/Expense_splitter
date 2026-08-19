from django.urls import path, include
from .views import RegisterView, LoginView, LogoutView, RefreshTokenView, ChangePasswordView, ProfileView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('refresh/', RefreshTokenView.as_view()),
    path('change_password/', ChangePasswordView.as_view()),
    path('profile/', ProfileView.as_view())
]
