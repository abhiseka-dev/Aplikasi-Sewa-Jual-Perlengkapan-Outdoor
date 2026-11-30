import sys
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

class LoginPage(QWidget):

    login_berhasil = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login Page")
        self.resize(800, 500)


        outer_layout = QVBoxLayout()
        outer_layout.addStretch(1)

        card = QFrame()
        card.setFrameShape(QFrame.StyledPanel)
        card.setFixedSize(360,320)

        card_layout = QVBoxLayout()
        card_layout.addStretch(1)
        card_layout.setContentsMargins(24,24,24,24)
        card_layout.setSpacing(12)
        
        self.selamat_datang = QLabel(
            "Selamat Datang Di Aplikasi Jual Sewa Perlengkapan Outdoor!"
        )
        self.selamat_datang.setAlignment(Qt.AlignCenter)
        self.selamat_datang.setWordWrap(True)

        self.username_entry = QLineEdit()
        self.username_entry.setPlaceholderText("Username")

        self.password_entry = QLineEdit()
        self.password_entry.setPlaceholderText("Password")
        
        layout_buttons = QHBoxLayout()
        self.register_button = QPushButton("Daftar")
        self.register_button.clicked.connect(self.fungsi_register)

        self.masuk_button = QPushButton("Masuk")
        self.masuk_button.clicked.connect(self.fungsi_login)

        for button in [self.register_button, self.masuk_button]:
            layout_buttons.addWidget(button)

        for widget in [self.selamat_datang, self.username_entry, self.password_entry]:
            card_layout.addWidget(widget)

        card_layout.addLayout(layout_buttons)
        card_layout.addStretch(1)
        card.setLayout(card_layout)

        h_center = QHBoxLayout()
        h_center.addStretch(1)
        h_center.addWidget(card)
        h_center.addStretch(1)

        outer_layout.addLayout(h_center)
        outer_layout.addStretch(1)
        self.setLayout(outer_layout)

    def fungsi_register(self):
        # MASUKKAN FUNGSI DISINI
        pass

    def fungsi_login(self):
        username = self.username_entry.text().strip()
        password = self.password_entry.text()

        if username and password:
            self.login_berhasil.emit(username)

