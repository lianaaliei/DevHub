from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

urlpatterns = [
    # Registration & email verification
    path("register/", views.RegisterView.as_view(), name="register"),
    path("verify-email/", views.VerifyEmailView.as_view(), name="verify-email"),
    path("resend-verification/", views.ResendVerificationEmailView.as_view(), name="resend-verification"),

    # JWT login / logout
    path("login/", TokenObtainPairView.as_view(), name="login"),
    path("login/refresh/", TokenRefreshView.as_view(), name="login-refresh"),
    path("logout/", views.LogoutView.as_view(), name="logout"),

    # Passwords
    path("password-reset/", views.PasswordResetRequestView.as_view(), name="password-reset"),
    path("password-reset/confirm/", views.PasswordResetConfirmView.as_view(), name="password-reset-confirm"),
    path("change-password/", views.ChangePasswordView.as_view(), name="change-password"),

    # Current user
    path("me/", views.MeView.as_view(), name="me"),

    # Public profiles & social graph
    path("users/<str:username>/", views.PublicProfileView.as_view(), name="public-profile"),
    path("users/<str:username>/follow/", views.FollowToggleView.as_view(), name="follow-toggle"),
    path("users/<str:username>/followers/", views.FollowersListView.as_view(), name="followers-list"),
    path("users/<str:username>/following/", views.FollowingListView.as_view(), name="following-list"),
]
