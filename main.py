import sys
from PyQt5.QtWidgets import QApplication, QStackedWidget, QVBoxLayout, QWidget, QLabel
from pages.loginPage import LoginPage

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplikasi Jual & Sewa Perlengkapan Outdoor")
        self.resize(1120,720)

        self.stack = QStackedWidget()

        self.login_page = LoginPage()

        # placeholder katalog page
        self.katalog_page = QWidget()
        katalog_layout = QVBoxLayout()
        self.info_user = QLabel("Halaman Katalog")
        katalog_layout.addWidget(self.info_user)
        self.katalog_page.setLayout(katalog_layout)

        self.stack.addWidget(self.login_page)   # index 0
        self.stack.addWidget(self.katalog_page) # index 1

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0,0,0,0)
        main_layout.addWidget(self.stack)
        self.setLayout(main_layout)

        self.login_page.login_berhasil.connect(self._pindah_ke_katalog)

    def _pindah_ke_katalog(self, username: str):
        self.info_user.setText(f"Selamat datang, {username} - Katalog Perlengkapan Outdoor")
        self.stack.setCurrentIndex(1)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())