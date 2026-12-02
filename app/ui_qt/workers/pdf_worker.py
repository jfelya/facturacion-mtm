"""Run the driverlog PDF step in a QThread so Word cannot freeze the window."""
from PySide6.QtCore import QObject, Signal

from ...driverpdf import process_days


class PdfWorker(QObject):
    finished = Signal(dict)
    failed = Signal(str)

    def __init__(self, root):
        super().__init__()
        self._root = root

    def run(self):
        try:
            result = process_days(self._root)
        except Exception as exc:  # noqa: BLE001 - reported to the UI
            self.failed.emit(f"{type(exc).__name__}: {exc}")
            return
        self.finished.emit(result)
