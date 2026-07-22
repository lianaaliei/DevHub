from django.contrib.auth.tokens import PasswordResetTokenGenerator


class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):
    """
    Reuses Django's battle-tested token generator (signed, time-limited,
    invalidated automatically once used) but mixes in the verification
    flag so a token becomes invalid the moment the email is confirmed.
    """

    def _make_hash_value(self, user, timestamp):
        return f"{user.pk}{timestamp}{user.is_email_verified}"


email_verification_token = EmailVerificationTokenGenerator()

# Django's default generator already mixes in the password hash + last_login,
# so a reset token is invalidated automatically once it's been used.
