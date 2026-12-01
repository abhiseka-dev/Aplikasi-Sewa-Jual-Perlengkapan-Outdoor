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
    self.setObjectName("LoginPage")
    self.setWindowTitle("Login Page")
    self.resize(800, 500)

    outer_layout = QVBoxLayout()
    outer_layout.addStretch(1)

    card = QFrame()
    card.setObjectName("LoginCard")
    card.setFrameShape(QFrame.StyledPanel)
    card.setFixedSize(360, 320)

    card_layout = QVBoxLayout()
    card_layout.addStretch(1)
    card_layout.setContentsMargins(24, 24, 24, 24)
    card_layout.setSpacing(12)

    self.selamat_datang = QLabel(
        "Selamat Datang Di Aplikasi Sewa Perlengkapan Outdoor!"
    )
    self.selamat_datang.setObjectName("JudulLabel")
    self.selamat_datang.setAlignment(Qt.AlignCenter)
    self.selamat_datang.setWordWrap(True)

    self.username_entry = QLineEdit()
    self.username_entry.setPlaceholderText("Username")

    self.password_entry = QLineEdit()
    self.password_entry.setPlaceholderText("Password")
    self.password_entry.setEchoMode(QLineEdit.Password)

    layout_buttons = QHBoxLayout()
    layout_buttons.setSpacing(10)

    self.register_button = QPushButton("Daftar")
    self.register_button.setObjectName("TombolSekunder")
    self.register_button.clicked.connect(self.fungsi_register)

    self.masuk_button = QPushButton("Masuk")
    self.masuk_button.setObjectName("TombolUtama")
    self.masuk_button.clicked.connect(self.fungsi_login)

    for button in [self.register_button, self.masuk_button]:
      layout_buttons.addWidget(button)

    for widget in [
        self.selamat_datang,
        self.username_entry,
        self.password_entry,
    ]:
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

    self._terapkan_style_monochrome()

  def _terapkan_style_monochrome(self):
    self.setStyleSheet("""
            QWidget#LoginPage {
                background-color: #111111;
                color: #F5F5F5;
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: 13px;
            }

            QFrame#LoginCard {
                background-color: #1A1A1A;
                border: 1px solid #333333;
                border-radius: 10px;
            }

            QLabel#JudulLabel {
                color: #FFFFFF;
                font-size: 15px;
                font-weight: 600;
            }

            QLineEdit {
                background-color: #121212;
                color: #FFFFFF;
                border: 1px solid #3A3A3A;
                border-radius: 6px;
                padding: 8px 10px;
                selection-background-color: #FFFFFF;
                selection-color: #111111;
            }

            QLineEdit:focus {
                border: 1px solid #FFFFFF;
                background-color: #161616;
            }

            QLineEdit::placeholder {
                color: #888888;
            }

            QPushButton#TombolUtama {
                background-color: #FFFFFF;
                color: #111111;
                border: 1px solid #FFFFFF;
                border-radius: 6px;
                padding: 8px 14px;
                font-weight: 600;
            }

            QPushButton#TombolUtama:hover {
                background-color: #E2E2E2;
                border-color: #E2E2E2;
            }

            QPushButton#TombolUtama:pressed {
                background-color: #BDBDBD;
                border-color: #BDBDBD;
            }

            QPushButton#TombolSekunder {
                background-color: transparent;
                color: #E5E5E5;
                border: 1px solid #555555;
                border-radius: 6px;
                padding: 8px 14px;
                font-weight: 500;
            }

            QPushButton#TombolSekunder:hover {
                background-color: #262626;
                border-color: #9A9A9A;
                color: #FFFFFF;
            }

            QPushButton#TombolSekunder:pressed {
                background-color: #333333;
            }
        """)

  def fungsi_register(self):
    # MASUKKAN FUNGSI DISINI
    pass

  def fungsi_login(self):
    username = self.username_entry.text().strip()
    password = self.password_entry.text()

    if username and password:
      self.login_berhasil.emit(username)


if __name__ == "__main__":
  app = QApplication(sys.argv)
  win = LoginPage()
  win.login_berhasil.connect(lambda u: print("Login sukses:", u))
  win.show()
  sys.exit(app.exec_())