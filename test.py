import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QStackedWidget,
    QButtonGroup
)

from PySide6.QtCore import Qt
from sympy import content
from pomdoro_timer import TimerApp

class TimerApp_test(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("JAHAT Students")
        self.resize(1100, 700)

        # Main Widget
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # =========================
        # Sidebar
        # =========================

        sidebar = QWidget()
        sidebar.setFixedWidth(210)
        sidebar.setObjectName("Sidebar")

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 10)
        sidebar_layout.setSpacing(10)

        title = QLabel("JAHAT STUDENTS")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(title)

        # Navigation Buttons
        self.btn_timer = QPushButton("  Pomodoro")
        self.btn_tasks = QPushButton("  Tasks")
        self.btn_settings = QPushButton("  Settings")

        self.buttons = [
            self.btn_timer,
            self.btn_tasks,
            self.btn_settings
        ]

        self.button_group = QButtonGroup(self)
        self.button_group.setExclusive(True)

        for index, btn in enumerate(self.buttons):

            btn.setCheckable(True)
            btn.setFixedHeight(45)
            btn.setObjectName("NavButton")

            self.button_group.addButton(btn)

            sidebar_layout.addWidget(btn)

            btn.clicked.connect(
                lambda checked=False, i=index:
                self.pages.setCurrentIndex(i)
            )

        sidebar_layout.addStretch()

        # =========================
        # Pages
        # =========================

        self.pages = QStackedWidget()

        self.timer_page = self.create_page(TimerApp())
        self.tasks_page = self.create_page("Task Management")
        self.settings_page = self.create_page("Settings")

        self.pages.addWidget(self.timer_page)
        self.pages.addWidget(self.tasks_page)
        self.pages.addWidget(self.settings_page)

        # First Page
        self.btn_timer.setChecked(True)

        # =========================
        # Main Layout
        # =========================
        main_layout.addWidget(self.pages)
        main_layout.addWidget(sidebar)
        

        # =========================
        # Stylesheet
        # =========================

        self.setStyleSheet("""
            QMainWindow {
                background-color: #202225;
            }

            #Sidebar {
                background-color: #3bb143;
            }

            QLabel {
                color: white;
                font-size: 17px;
                font-weight: bold;
            }

            QPushButton#NavButton {
                color: #b5bac1;
                background-color: transparent;
                border: none;
                border-radius: 7px;
                text-align: left;
                padding-left: 15px;
                font-size: 14px;
            }

            QPushButton#NavButton:hover {
                background-color: #4f7942;
                color: white;
            }

            QPushButton#NavButton:checked {
                background-color: #0b6623;
                color: white;
                font-weight: bold;
            }
        """)

    # =========================
    # Page Creator
    # =========================

    def create_page(self, content):

        page = QWidget()
        layout = QVBoxLayout(page)

        if isinstance(content, QWidget):
            layout.addWidget(content)

        elif isinstance(content, str):
            label = QLabel(content)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(label)

        return page


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = TimerApp_test()
    window.show()

    sys.exit(app.exec())
