"""Carries Session callbacks, which may run on a worker thread, onto the GUI thread as Qt signals."""

from PyQt6.QtCore import QObject, pyqtSignal


class SessionBridge(QObject):
    transcript = pyqtSignal(str, str)
    advice = pyqtSignal(object)
    state = pyqtSignal(str)
    error = pyqtSignal(str)
    recovered = pyqtSignal()

    def __init__(self, session, parent=None):
        super().__init__(parent)
        self._active = True
        session.subscribe("transcript", self._on_transcript)
        session.subscribe("advice", self._on_advice)
        session.subscribe("state", self._on_state)
        session.subscribe("error", self._on_error)
        session.subscribe("recovered", self._on_recovered)

    @property
    def active(self) -> bool:
        return self._active

    def stop(self) -> None:
        """Stop forwarding. The session has no unsubscribe, so later callbacks are dropped here."""
        self._active = False

    def _on_transcript(self, speaker, text):
        self._forward("transcript", str(speaker), str(text))

    def _on_advice(self, advice):
        self._forward("advice", advice)

    def _on_state(self, state):
        self._forward("state", str(state))

    def _on_error(self, exc):
        self._forward("error", str(exc) or type(exc).__name__)

    def _on_recovered(self):
        self._forward("recovered")

    def _forward(self, name, *args):
        if not self._active:
            return
        try:
            # Looking the signal up already raises once the Qt object is deleted.
            getattr(self, name).emit(*args)
        except RuntimeError:
            # The Qt object was deleted while the session worker was still running.
            self._active = False
