from __future__ import annotations
from PySide6.QtWidgets import QApplication, QInputDialog, QMessageBox
from overlay.application.auth import AuthService
from overlay.application.overlay import OverlayWindow


class Application:
    def __init__(self, auth: AuthService) -> None:
        self._auth = auth
        self._overlay = OverlayWindow()

    def run(self, qt_app: QApplication) -> None:
        if not self._authenticate():
            QMessageBox.critical(None, "Access denied", "Login required")
            return

        self._overlay.show()
        qt_app.exec()

    def _authenticate(self) -> bool:
        email, ok = QInputDialog.getText(None, "Login", "Email")
        if not ok:
            return False

        password, ok = QInputDialog.getText(
            None,
            "Login",
            "Password",
            QInputDialog.Password,
        )
        if not ok:
            return False

        try:
            self._auth.login(email, password)
            return True
        except Exception:
            return False