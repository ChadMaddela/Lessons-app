"""CSRF for an app with no login.

DRF exempts its views from Django's CSRF middleware and only checks CSRF for logged-in users. With no login, every
API call would go unchecked. This authentication class runs the CSRF check on every request instead.
"""

from __future__ import annotations

from django.middleware.csrf import CsrfViewMiddleware
from rest_framework import exceptions
from rest_framework.authentication import BaseAuthentication


class _Check(CsrfViewMiddleware):
    def _reject(self, request, reason):
        return reason


class EnforceCsrf(BaseAuthentication):
    def authenticate(self, request):
        check = _Check(lambda req: None)
        check.process_request(request)
        reason = check.process_view(request, None, (), {})
        if reason:
            raise exceptions.PermissionDenied(f"CSRF failed: {reason}")
        return None
