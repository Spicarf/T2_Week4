import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QComboBox, QLabel
)
from PySide6.QtCore import Qt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kalkulator Sederhana")
        self.setFixedSize(320, 350)

        # STYLE
        self.setStyleSheet("""
            QWidget {
                background-color: white;
            }

            QLineEdit {
                color: black;
                background-color: #f5f5f5;
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 6px;
            }

            QLineEdit::placeholder {
                color: #666;
            }

            QComboBox {
                color: black;
                background-color: #f5f5f5;
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 6px;
            }

            QPushButton {
                border-radius: 6px;
                padding: 8px;
                font-size: 14px;
            }

            QPushButton#equal {
                background-color: gray;
                color: white;
            }

            QPushButton#reset {
                background-color: red;
                color: white;
            }

            QLabel#result {
                background-color: #eeeeee;
                color: black;
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        main_layout = QVBoxLayout()

        # Input angka pertama
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Masukkan angka pertama")
        main_layout.addWidget(self.input1)

        # Pilihan operasi
        self.operation = QComboBox()
        self.operation.addItems(["+", "-", "×", "÷"])
        main_layout.addWidget(self.operation)

        # Input angka kedua
        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Masukkan angka kedua")
        main_layout.addWidget(self.input2)

        # Tombol layout
        button_layout = QHBoxLayout()

        self.btn_equal = QPushButton("=")
        self.btn_equal.setObjectName("equal")

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setObjectName("reset")

        button_layout.addWidget(self.btn_equal, 7)
        button_layout.addSpacing(5)
        button_layout.addWidget(self.btn_reset, 3)

        main_layout.addLayout(button_layout)

        # Hasil
        self.result_label = QLabel("Hasil akan muncul di sini")
        self.result_label.setObjectName("result")
        self.result_label.setWordWrap(True)
        self.result_label.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.result_label.setMinimumHeight(10)

        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

        # Event
        self.btn_equal.clicked.connect(self.calculate)
        self.btn_reset.clicked.connect(self.reset)

    def calculate(self):
        text1 = self.input1.text().strip()
        text2 = self.input2.text().strip()

        # Validasi kosong
        if not text1 and not text2:
            self.result_label.setText("Mohon masukkan angka pertama dan kedua")
            return

        if not text1:
            self.result_label.setText("Mohon masukkan angka pertama")
            return

        if not text2:
            self.result_label.setText("Mohon masukkan angka kedua")
            return

        # Validasi angka
        try:
            num1 = float(text1)
        except ValueError:
            self.result_label.setText("Angka pertama tidak valid.\nMohon masukkan angka.")
            return

        try:
            num2 = float(text2)
        except ValueError:
            self.result_label.setText("Angka kedua tidak valid.\nMohon masukkan angka.")
            return

        # Operasi
        op = self.operation.currentText()

        try:
            if op == "+":
                result = num1 + num2
            elif op == "-":
                result = num1 - num2
            elif op == "×":
                result = num1 * num2
            elif op == "÷":
                if num2 == 0:
                    self.result_label.setText("Error: Tidak bisa dibagi dengan nol")
                    return
                result = num1 / num2

            if int(result) == result:
                    result = int(result)

            self.result_label.setText(f"Hasil: {result}")

        except Exception:
            self.result_label.setText("Terjadi kesalahan saat perhitungan")

    def reset(self):
        self.input1.clear()
        self.input2.clear()
        self.result_label.setText("Hasil akan muncul di sini")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())