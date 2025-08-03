from ..exceptions import OperationException

class AuthenticationService:
    def checkUserNameAndPassword(self, userName: str, password: str) -> None:
        if userName != "admin":
            raise OperationException.notFound(["userName"], "Tên tài khoản")
        
        if password != "admin123":
            raise OperationException(["password"], "Mật khẩu")