import sys
from pos.configuration import Configuration
from pos.controller import Controller
from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException
from pos.exception.invalid_logout_exception import InvalidLogoutException
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                             QWidget, QLabel, QLineEdit, QPushButton, QMessageBox)

class PosGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        self.controller = Controller()
        self.is_logged_in = False
        self.setWindowTitle("Point of Sales System")
        self.setGeometry(100, 100, 400, 300)
        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        # Login section
        login_group = QVBoxLayout()
        login_group.addWidget(QLabel("Login"))
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username (mohan)")
        login_group.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password (123456)")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        login_group.addWidget(self.password_input)

        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.login)
        login_group.addWidget(self.login_btn)

        self.logout_btn = QPushButton("Logout")
        self.logout_btn.clicked.connect(self.logout)
        self.logout_btn.setEnabled(False)
        login_group.addWidget(self.logout_btn)

        layout.addLayout(login_group)
        layout.addStretch()

    def login(self):
        try:
            username = self.username_input.text()
            password = self.password_input.text()
            self.controller.login(username, password)
            self.is_logged_in = True
            self.login_btn.setEnabled(False)
            self.logout_btn.setEnabled(True)
            self.username_input.clear()
            self.password_input.clear()
            QMessageBox.information(self, "Success", "Logged in successfully")
        except (InvalidLoginException, DuplicateLoginException) as e:
            QMessageBox.warning(self, "Login Failed", str(e))

    def logout(self):
        try:
            self.controller.logout()
            self.is_logged_in = False
            self.login_btn.setEnabled(True)
            self.logout_btn.setEnabled(False)
            QMessageBox.information(self, "Success", "Logged out successfully")
        except InvalidLogoutException as e:
            QMessageBox.warning(self, "Logout Failed", str(e))

def main():
    app = QApplication(sys.argv)
    window = PosGUI()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()