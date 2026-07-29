# DevHub — Backend Scaffold

This is the foundation for DevHub: one Django project, multiple apps
(`accounts`, `repos`, `boards`, `chat`, `docs_app`). This first pass makes
**auth + user profiles fully working**; the other apps are stubbed
(installed, wired into URLs/Channels, but no models/endpoints yet) so the
project runs end-to-end today and each feature has a clear home to grow into.

## What's implemented (accounts app)

- Custom `User` model (email, avatar, cover image, bio, skills, tech stack,
  website, GitHub/LinkedIn links, location, join date via `date_joined`)
- `Follow` model → `followers` / `following` with counts on the profile
- JWT auth (`djangorestframework-simplejwt`): login, refresh, logout
  (blacklists the refresh token)
- Register (with password confirmation + Django's password validators)
- Email verification (signed token, sent via email, confirmed via API)
- Password reset (request + confirm, using Django's built-in token generator)
- Change password (requires current password)
- Edit profile (`PATCH /api/auth/me/`)
- Delete account (requires password confirmation)
- Public profile view by username
- Follow / unfollow, followers list, following list
- Two-factor flag on the model (`two_factor_enabled`) — actual TOTP flow
  is not implemented yet, left for a later pass since it's marked optional

## Not implemented yet (intentionally stubbed)

- `repos` — repositories, file manager, README editor, stars/forks/watch
- `boards` — Kanban boards, lists, cards, checklists
- `chat` — real-time chat over Django Channels (routing is wired up, no
  consumers yet)
- `docs_app` — Notion-style nested documentation pages
- Dashboard, notifications, activity feed, analytics, global search

## API endpoints (accounts)

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | `/api/auth/register/` | — | Create account, sends verification email |
| POST | `/api/auth/verify-email/` | — | `{uid, token}` → confirm email |
| POST | `/api/auth/resend-verification/` | ✓ | Resend verification email |
| POST | `/api/auth/login/` | — | `{username, password}` → access + refresh tokens |
| POST | `/api/auth/login/refresh/` | — | `{refresh}` → new access token |
| POST | `/api/auth/logout/` | ✓ | `{refresh}` → blacklists it |
| POST | `/api/auth/password-reset/` | — | `{email}` → sends reset link |
| POST | `/api/auth/password-reset/confirm/` | — | `{uid, token, new_password}` |
| POST | `/api/auth/change-password/` | ✓ | `{old_password, new_password}` |
| GET/PATCH/DELETE | `/api/auth/me/` | ✓ | View, edit, or delete your own account |
| GET | `/api/auth/users/<username>/` | — | Public profile |
| POST | `/api/auth/users/<username>/follow/` | ✓ | Toggle follow |
| GET | `/api/auth/users/<username>/followers/` | — | List followers |
| GET | `/api/auth/users/<username>/following/` | — | List following |

## Running it locally

Requires PostgreSQL and Redis running locally (Redis is only needed once
the `chat` app grows real consumers, but `channels_redis` is configured
from day one).

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Note: `EMAIL_BACKEND` isn't set in `.env.example`, so Django defaults to
printing emails to the console — verification/reset links will show up in
your terminal during local development. Point `EMAIL_BACKEND` at a real
SMTP backend for production.

## Notes on choices made

- **App split**: `docs_app` (not `docs`) to avoid any ambiguity with
  Django's own docs tooling/naming.
- **Skills/tech stack** are stored as a `JSONField` list rather than a
  separate model for now — simplest thing that lets the frontend render
  chips; can be normalized into a `Skill` model later if you want
  autocomplete/search across skills.
- **Password reset** uses Django's built-in `PasswordResetTokenGenerator`
  (auto-invalidates once the password changes). **Email verification**
  uses a small subclass of it so the token invalidates once verified.
- Registration currently activates the account immediately and treats
  email verification as a separate flag (`is_email_verified`) rather than
  blocking login — adjust in `RegisterView`/`MeView` if you'd rather
  require verification before login.
