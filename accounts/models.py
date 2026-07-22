from django.contrib.auth.models import AbstractUser
from django.db import models


def avatar_upload_path(instance, filename):
    return f"avatars/{instance.id}/{filename}"


def cover_upload_path(instance, filename):
    return f"covers/{instance.id}/{filename}"


class User(AbstractUser):
    """
    Custom user model. Extends Django's built-in auth user with the profile
    fields DevHub needs. `date_joined` (inherited) serves as "join date".
    """

    email = models.EmailField(unique=True)
    is_email_verified = models.BooleanField(default=False)

    avatar = models.ImageField(upload_to=avatar_upload_path, blank=True, null=True)
    cover_image = models.ImageField(upload_to=cover_upload_path, blank=True, null=True)
    bio = models.CharField(max_length=280, blank=True)

    # Simple comma-free lists stored as JSON so the frontend can render chips
    # without needing a separate Skill/Tech model yet.
    skills = models.JSONField(default=list, blank=True)
    tech_stack = models.JSONField(default=list, blank=True)

    website = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    location = models.CharField(max_length=120, blank=True)

    two_factor_enabled = models.BooleanField(default=False)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email"]

    class Meta:
        ordering = ["-date_joined"]

    def __str__(self):
        return self.username

    @property
    def followers_count(self):
        return self.followers.count()

    @property
    def following_count(self):
        return self.following.count()


class Follow(models.Model):
    """A follows B. `related_name`s are chosen so `user.followers` /
    `user.following` read naturally from the User side."""

    follower = models.ForeignKey(
        User, related_name="following", on_delete=models.CASCADE
    )
    following = models.ForeignKey(
        User, related_name="followers", on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("follower", "following")
        constraints = [
            models.CheckConstraint(
                check=~models.Q(follower=models.F("following")),
                name="user_cannot_follow_self",
            )
        ]

    def __str__(self):
        return f"{self.follower} -> {self.following}"
