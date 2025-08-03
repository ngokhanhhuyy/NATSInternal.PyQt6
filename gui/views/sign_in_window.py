from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from ..common.widgets.line_edit import LineEdit
from ..models.authentication.sign_in_model import SignInModel

class SignInWindow(QWidget):
    _space = 5

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Đăng nhập")
        self.setFixedWidth(400)
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowTitleHint |
            Qt.WindowType.WindowCloseButtonHint)


        self._model = SignInModel()
        self._initializeUi()
        self._model.propertyChanged.connect(self._onModelPropertyChanged)

    def _initializeUi(self):
        layout = QVBoxLayout()
        self.setLayout(layout)

        self._userNameTextBox = LineEdit()
        self._userNameTextBox.setPlaceholderText("Tên tài khoản")
        self._userNameTextBox.setMaxLength(30)
        self._userNameTextBox.textChanged.connect(self._onTextBoxesTextChanged)
        self._userNameTextBox.textChanged.connect(self._model.setUserName)
        layout.addWidget(self._userNameTextBox)

        self._passwordTextBox = LineEdit()
        self._passwordTextBox.setPlaceholderText("Mật khẩu")
        self._passwordTextBox.setMaxLength(30)
        self._passwordTextBox.setEchoMode(QLineEdit.EchoMode.Password)
        self._passwordTextBox.textChanged.connect(self._onTextBoxesTextChanged)
        self._passwordTextBox.textChanged.connect(self._model.setPassword)
        layout.addWidget(self._passwordTextBox)

        self._signInButton = QPushButton()
        self._signInButton.setText("Đăng nhập")
        self._signInButton.setDisabled(True)
        self._signInButton.setCursor(Qt.CursorShape.PointingHandCursor)
        self._signInButton.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        self._signInButton.clicked.connect(self._model.signIn)
        layout.addWidget(self._signInButton, alignment=Qt.AlignmentFlag.AlignRight)

    def _onModelPropertyChanged(self, propertyName: str):
        match propertyName:
            case "userName":
                self._userNameTextBox.setText(self._model.getUserName())
            case "userName":
                self._userNameTextBox.setText(self._model.getUserName())
            case "password":
                self._passwordTextBox.setText(self._model.getPassword())
            case _:
                pass

    def _onTextBoxesTextChanged(self):
        isSignInButtonDisabled = not self._userNameTextBox.text() or not self._passwordTextBox.text()
        self._signInButton.setDisabled(isSignInButtonDisabled)
        