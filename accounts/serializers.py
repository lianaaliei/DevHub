from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password", "password_confirm")

    def validate(self, attrs):
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password_confirm": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password_confirm")
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.is_active = True  # active immediately; email verification is separate
        user.save()
        return user


class PublicUserSerializer(serializers.ModelSerializer):
    """What anyone can see on a user's public profile."""

    followers_count = serializers.IntegerField(read_only=True)
    following_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "avatar",
            "cover_image",
            "bio",
            "skills",
            "tech_stack",
            "website",
            "github_url",
            "linkedin_url",
            "location",
            "date_joined",
            "followers_count",
            "following_count",
        )
        read_only_fields = fields


class MeSerializer(serializers.ModelSerializer):
    """Extended view of the currently authenticated user, including
    private fields the public serializer doesn't expose."""

    followers_count = serializers.IntegerField(read_only=True)
    following_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "is_email_verified",
            "avatar",
            "cover_image",
            "bio",
            "skills",
            "tech_stack",
            "website",
            "github_url",
            "linkedin_url",
            "location",
            "date_joined",
            "two_factor_enabled",
            "followers_count",
            "following_count",
        )
        read_only_fields = ("id", "email", "is_email_verified", "date_joined", "followers_count", "following_count")


class UpdateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "avatar",
            "cover_image",
            "bio",
            "skills",
            "tech_stack",
            "website",
            "github_url",
            "linkedin_url",
            "location",
        )


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, validators=[validate_password])


class PasswordResetRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()


class PasswordResetConfirmSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True, validators=[validate_password])


class VerifyEmailSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()


class DeleteAccountSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True)
