from __future__ import annotations

from typing import override

from osint_engine_v0.application.errors.application_error import ApplicationError
from osint_engine_v0.domain.errors.error_category import ErrorCategory


class AuthError(ApplicationError, error_code=None): ...


class InvalidCredentialsError(
    AuthError,
    error_code="AUTH_INVALID_CREDENTIALS",
    category=ErrorCategory.UNAUTHORIZED,
):
    username: str

    @override
    def __init__(self, *, username: str) -> None:
        super().__init__(username=username)

    @override
    def _build_message(self) -> str:
        return f"Invalid credentials for user '{self.username}'."


class UsernameTakenError(
    AuthError, error_code="AUTH_USERNAME_TAKEN", category=ErrorCategory.CONFLICT
):
    username: str

    @override
    def __init__(self, *, username: str) -> None:
        super().__init__(username=username)

    @override
    def _build_message(self) -> str:
        return f"Username '{self.username}' is already taken."
