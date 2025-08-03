from PyQt6.QtCore import *
from core.exceptions import OperationException
from core.services.authentication_service import AuthenticationService

class SignInModel(QObject):
    propertyChanged = pyqtSignal(str)
    signInCompleted = pyqtSignal(bool)

    def __init__(self):
        super().__init__()
        self._service = AuthenticationService()
        
        self._userName = ""
        self._password = ""

        self._errors: dict[str, str] = { }

    def getUserName(self) -> str:
        return self._userName
    
    def setUserName(self, userName: str) -> None:
        self._userName = userName
        self.propertyChanged.emit("userName")

    def getPassword(self) -> str:
        return self._password
    
    def setPassword(self, password: str) -> None:
        self._password = password
        self.propertyChanged.emit("password")

    def getErrors(self) -> dict[str, str]:
        return self._errors

    def signIn(self) -> None:
        try:
            self._service.checkUserNameAndPassword(self._userName, self._password)
            self.signInCompleted.emit(True)
        except OperationException as exception:
            self._errors = exception.getErrors()
            self.propertyChanged.emit("errors")
            self.signInCompleted.emit(False)