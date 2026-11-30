from PyQt5.QtWidgets import (
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QApplication,
    QWidget,
    QLabel
    )
import sys

class LoginPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login Page")
        self.resize(200,250)

        layout_root = QVBoxLayout()
        self.selamat_datang = QLabel("Selamat Datang Di Aplikasi Jual Sewa Perlengkapan Outdoor!")
        self.username_entry = QLineEdit()
        self.username_entry.setPlaceholderText("Username")
        self.password_entry = QLineEdit()
        self.password_entry.setPlaceholderText("Password")
        
        layout_buttons = QHBoxLayout()
        self.register_button = QPushButton("Daftar")
        self.register_button.clicked.connect(self.fungsi_register)
        self.masuk_button = QPushButton("Masuk")
        self.masuk_button.clicked.connect(self.fungsi_login)
        isi_buttons = [self.register_button, self.masuk_button]
        for isi in isi_buttons:
            layout_buttons.addWidget(isi)

        isi_layout = [self.selamat_datang, self.username_entry, self.password_entry]
        for isi in isi_layout:
            layout_root.addWidget(isi)

        layout_root.addLayout(layout_buttons)
        self.setLayout(layout_root)

    def fungsi_register(self):
        # MASUKKAN FUNGSI DISINI
        pass

    def fungsi_login(self):
        # MASUKKAN FUNGSI DISINI
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginPage()
    window.show()
    sys.exit(app.exec())