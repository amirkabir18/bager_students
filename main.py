import sys
from PySide6.QtWidgets import QApplication

from pomdoro_timer import TimerApp

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TimerApp()
    window.show()
    sys.exit(app.exec())