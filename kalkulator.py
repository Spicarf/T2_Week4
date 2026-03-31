#Nama : Raffi Fatthoni
#NIM  : F1D02310133
#Kelas: C


import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QComboBox, QLabel, QMessageBox
)
from PySide6.QtCore import Qt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kalkulator Mini")
        self.setFixedSize(360, 420)

        # STYLE
        self.setStyleSheet("""
            QWidget {
                background-color: #e9eef3;  /* abu kebiruan biar beda dari putih */
                font-family: Arial;
            }

            QLabel {
                color: #2c3e50;
                font-size: 13px;
            }

            QLineEdit {
                background-color: #ffffff;
                color: black;
                border: 2px solid #bfc9d1;
                border-radius: 8px;
                padding: 8px;
            }

            QLineEdit:focus {
                border: 2px solid #3498db;
            }

            QLineEdit[valid="false"] {
                border: 2px solid #e74c3c;
                background-color: #fdecea;
            }

            QComboBox {
                background-color: #ffffff;
                color: black;
                border: 2px solid #bfc9d1;
                border-radius: 8px;
                padding: 6px;
            }

            QLabel#error {
                color: #e74c3c;
                font-size: 11px;
            }

            QPushButton {
                border-radius: 8px;
                padding: 10px;
                font-weight: bold;
            }

            QPushButton#hitung {
                background-color: #3498db;
                color: white;
            }

            QPushButton#hitung:hover {
                background-color: #2980b9;
            }

            QPushButton#hitung:disabled {
                background-color: #bdc3c7;
                color: #7f8c8d;
            }

            QPushButton#reset {
                background-color: #e74c3c;
                color: white;
            }

            QPushButton#reset:hover {
                background-color: #c0392b;
            }

            QLabel#result {
                background-color: #dfe6e9;
                color: black;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
            }

            QLabel#footer {
                color: #7f8c8d;
                font-size: 10px;
            }
        """)

        layout = QVBoxLayout()

        # Title
        title = QLabel("Kalkulator")
        title.setObjectName("title")
        layout.addWidget(title)

        # Input 1
        layout.addWidget(QLabel("Angka Pertama"))
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Contoh: 10")
        layout.addWidget(self.input1)

        # Operasi
        layout.addWidget(QLabel("Operasi"))
        self.operation = QComboBox()
        self.operation.addItems(["+ Tambah", "- Kurang", "× Kali", "÷ Bagi"])
        layout.addWidget(self.operation)

        # Input 2
        layout.addWidget(QLabel("Angka Kedua"))
        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Contoh: 5")
        layout.addWidget(self.input2)

        # Error label
        self.error_label = QLabel("")
        self.error_label.setObjectName("error")
        layout.addWidget(self.error_label)

        # Tombol
        btn_layout = QHBoxLayout()

        self.btn_hitung = QPushButton("Hitung [Enter]")
        self.btn_hitung.setObjectName("hitung")
        self.btn_hitung.setEnabled(False)

        self.btn_reset = QPushButton("Reset [Esc]")
        self.btn_reset.setObjectName("reset")

        btn_layout.addWidget(self.btn_hitung, 7)
        btn_layout.addWidget(self.btn_reset, 3)

        layout.addLayout(btn_layout)

        # Hasil
        self.result_label = QLabel("Hasil: -")
        self.result_label.setObjectName("result")
        self.result_label.setWordWrap(True)
        layout.addWidget(self.result_label)

        # Footer (biar beda dari contoh)
        self.footer = QLabel("Status: Menunggu input...")
        self.footer.setObjectName("footer")
        layout.addWidget(self.footer)

        self.setLayout(layout)

        # EVENT
        self.input1.textChanged.connect(self.validate)
        self.input2.textChanged.connect(self.validate)
        self.btn_hitung.clicked.connect(self.calculate)
        self.btn_reset.clicked.connect(self.reset)

    def is_number(self, text):
        try:
            float(text)
            return True
        except:
            return False

    def validate(self):
        t1 = self.input1.text()
        t2 = self.input2.text()

        v1 = self.is_number(t1)
        v2 = self.is_number(t2)

        self.set_valid(self.input1, v1 or not t1)
        self.set_valid(self.input2, v2 or not t2)

        if not t1 or not t2:
            self.error_label.setText("⚠ Lengkapi kedua input")
        elif not v1 and not v2:
            self.error_label.setText("⚠ Kedua input bukan angka")
        elif not v1:
            self.error_label.setText("⚠ Angka pertama bukan angka")
        elif not v2:
            self.error_label.setText("⚠ Angka kedua bukan angka")
        else:
            self.error_label.setText("")

        self.btn_hitung.setEnabled(v1 and v2)

    def set_valid(self, widget, valid):
        widget.setProperty("valid", valid)
        widget.style().unpolish(widget)
        widget.style().polish(widget)

    def calculate(self):
        num1 = float(self.input1.text())
        num2 = float(self.input2.text())
        op = self.operation.currentIndex()

        try:
            if op == 0:
                result = num1 + num2
            elif op == 1:
                result = num1 - num2
            elif op == 2:
                result = num1 * num2
            elif op == 3:
                if num2 == 0:
                    self.result_label.setText("Error: tidak bisa bagi nol")
                    return
                result = num1 / num2

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.result_label.setText(f"Hasil: {result}")
            self.footer.setText("Status: Perhitungan berhasil")

        except:
            self.result_label.setText("Terjadi error")
            self.footer.setText("Status: Error")

    def reset(self):
        self.input1.clear()
        self.input2.clear()
        self.result_label.setText("Hasil: -")
        self.footer.setText("Status: Reset berhasil")
        self.btn_hitung.setEnabled(False)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            if self.btn_hitung.isEnabled():
                self.calculate()
        elif event.key() == Qt.Key_Escape:
            self.reset()

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Keluar",
            "Yakin ingin keluar?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())