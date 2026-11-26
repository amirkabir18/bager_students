import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QInputDialog,QLineEdit
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


class TimerApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Focus Timer")
        self.resize(900, 600)
        self.setMinimumSize(320, 250)
        self.setStyleSheet("background-color: #080808;")

        self.remaining = 0
        self.initial_time = 0

        # Timer engine
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_timer)

        self.create_ui()

    def create_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 35, 35, 35)
        layout.setSpacing(25)

        # Title
        title = QLabel("FOCUS TIMER")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: #777777;
            font-size: 13px;
            font-weight: bold;
            letter-spacing: 4px;
        """)

        # Time label
        self.time_label = QLabel("00:00")
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setFont(QFont("Segoe UI", 55, QFont.Weight.Bold))
        self.time_label.setStyleSheet("""
            color: #FFFFFF;
            background: transparent;
        """)

        # Double click event
        self.time_label.mouseDoubleClickEvent = self.edit_time

        hint = QLabel("DOUBLE CLICK TO SET TIME")
        hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hint.setStyleSheet("""
            color: #555555;
            font-size: 10px;
            letter-spacing: 2px;
        """)

        # Buttons
        self.start_btn = QPushButton("START")
        self.stop_btn = QPushButton("STOP")
        self.reset_btn = QPushButton("RESTART")

        buttons = [self.start_btn, self.stop_btn, self.reset_btn]

        for btn in buttons:
            btn.setMinimumSize(80, 40)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #191919;
                    color: white;
                    border: 1px solid #333333;
                    border-radius: 12px;
                    font-size: 11px;
                    font-weight: bold;
                }

                QPushButton:hover {
                    background-color: #292929;
                    border: 1px solid #777777;
                }

                QPushButton:pressed {
                    background-color: #444444;
                }
            """)

        # Start button special color
        self.start_btn.setStyleSheet("""
            QPushButton {
                background-color: #00C896;
                color: #000000;
                border: none;
                border-radius: 12px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #00E0AA;
            }
        """)

        self.start_btn.clicked.connect(self.start_timer)
        self.stop_btn.clicked.connect(self.stop_timer)
        self.reset_btn.clicked.connect(self.reset_timer)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)

        for btn in buttons:
            button_layout.addWidget(btn)

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(self.time_label)
        layout.addWidget(hint)
        layout.addStretch()
        layout.addLayout(button_layout)

    # Start
    def start_timer(self):
        if self.remaining > 0:
            self.timer.start(1000)

    # Stop
    def stop_timer(self):
        self.timer.stop()

    # Restart
    def reset_timer(self):
        self.timer.stop()
        self.remaining = self.initial_time
        self.show_time()

    # Update every second
    def update_timer(self):
        if self.remaining > 0:
            self.remaining -= 1
            self.show_time()

        if self.remaining <= 0:
            self.timer.stop()
            self.remaining = 0
            self.show_time()

    # Display time
    def show_time(self):
        minutes, seconds = divmod(self.remaining, 60)
        self.time_label.setText(f"{minutes:02}:{seconds:02}")

    # Set time with double click
    def edit_time(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.timer.stop()

        dialog = QLineEdit(self)

        dialog.setWindowTitle("Set Timer")
        dialog.setLabelText("Enter duration (seconds):")
        dialog.setInputMode(QInputDialog.InputMode.IntInput)

        dialog.setIntValue(self.remaining)
        dialog.setIntMinimum(1)
        dialog.setIntMaximum(599999)

        dialog.setStyleSheet("""
            QInputDialog {
                background-color: #000000;
                color: black;
            }

            QLabel {
                color: white;
                font-size: 14px;
            }

            QSpinBox {
                background-color: #000000;
                color: #ffffff;
                border: 2px solid #000000;
                border-radius: 6px;
                padding: 8px;
                font-size: 16px;
                font-weight: bold;
            }

            QPushButton {
                background-color: #00C896;
                color: #000000;
                border: none;
                border-radius: 12px;
                font-size: 11px;
                font-weight: bold;
                padding: 8px 12px;
            }

            QPushButton:hover {
                background-color: #00E0AA;
            }
        """)

        if dialog.exec():
            seconds = dialog.intValue()

            self.remaining = seconds
            self.initial_time = seconds
            self.show_time()



if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = TimerApp()
    window.show()

    sys.exit(app.exec())

