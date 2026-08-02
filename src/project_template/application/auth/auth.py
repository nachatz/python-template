from __future__ import annotations
from dataclasses import dataclass
from typing import Optional
from api import AuthAPI


@dataclass(frozen=True)
class Session:
    token: str
    user_id: str


class AuthService:
    def __init__(self, api: AuthAPI) -> None:
        self._api = api
        self._session: Optional[Session] = None

    def login(self, email: str, password: str) -> Session:
        data = self._api.login(email, password)
        session = Session(token=data["token"], user_id=data["user_id"])
        self._session = session
        return session

    def require_session(self) -> Session:
        if not self._session:
            raise RuntimeError("Not authenticated")
        return self._session