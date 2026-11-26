import sys 
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout, 
    QLabel, QPushButton, 
    QTableWidget,
    QApplication
)
class TableApp (QWidget):
    def __init__(self):
        super().__init__()
        self.resize(600, 400)
        layout = QVBoxLayout()
        self.setLayout(layout)
    def create_table(self):
        table = QTableWidget()
        table.setRowCount(5)
        table.setColumnCount(3)
        table.setHorizontalHeaderLabels(["Name", "Age", "City"])
        data = [
            ["Alice", "25", "New York"],
            ["Bob", "30", "Los Angeles"],
            ["Charlie", "22", "Chicago"],
            ["David", "28", "Houston"],
            ["Eva", "35", "Phoenix"]
        ]
        for row, row_data in enumerate(data):
            for column, cell_data in enumerate(row_data):
                table.setItem(row, column, QTableWidget(cell_data))
        self.layout().addWidget(table)

if __name__ =="__main__":
    app = QApplication(sys.argv)
    table_app = TableApp()
    table_app.show()
    sys.exit(app.exec())