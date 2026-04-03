import sys
from pos.configuration import Configuration
from pos.controller import Controller
from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException
from pos.exception.invalid_logout_exception import InvalidLogoutException
from pos.gui.product_gui import ProductGUI
from pos.gui.sale_gui import SaleGUI
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QLabel, QLineEdit, QPushButton,
                             QMessageBox, QStackedWidget, QScrollArea)

class PosGUI(QMainWindow):
    """Main GUI window for the Point of Sales system."""

    def __init__(self):
        """Initialize PosGUI, controller, and UI."""
        super().__init__()
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        self.controller = Controller()
        self.setWindowTitle("Point of Sales System")
        self.setGeometry(100, 100, 800, 700)
        self.init_ui()

    def init_ui(self):
        """Build stacked layout: login screen and main screen."""
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)
        self.stack.addWidget(self._build_login_screen())   # index 0
        self.stack.addWidget(self._build_main_screen())    # index 1
        self.stack.setCurrentIndex(0)

    def _build_login_screen(self):
        """Build and return the login screen widget."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(100, 150, 100, 150)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Point of Sales System - Login"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.login)
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addWidget(self.login_btn)
        return widget

    def _build_main_screen(self):
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        """Build and return the main screen widget with product/sale tabs."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        top_bar = QHBoxLayout()
        self.logged_in_label = QLabel("Logged in")
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        top_bar.addWidget(self.logged_in_label)
        top_bar.addStretch()
        top_bar.addWidget(logout_btn)
        layout.addLayout(top_bar)
        self.product_gui = ProductGUI(self.controller)
        layout.addWidget(self.product_gui)
        self.sale_gui = SaleGUI(self.controller)
        layout.addWidget(self.sale_gui)

        scroll_area.setWidget(widget)
        return scroll_area

    def login(self):
        """Handle login button: call controller.login (US01)."""
        try:
            username = self.username_input.text()
            password = self.password_input.text()
            self.controller.login(username, password)
            self.logged_in_label.setText(f"Logged in as: {username}")
            self.username_input.clear()
            self.password_input.clear()
            self.stack.setCurrentIndex(1)
        except (InvalidLoginException, DuplicateLoginException) as e:
            QMessageBox.warning(self, "Login Failed", str(e))

    def logout(self):
        """Handle logout button: call controller.logout (US02)."""
        try:
            self.controller.logout()
            self.stack.setCurrentIndex(0)
        except InvalidLogoutException as e:
            QMessageBox.warning(self, "Logout Failed", str(e))

def main():
    app = QApplication(sys.argv)
    window = PosGUI()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()