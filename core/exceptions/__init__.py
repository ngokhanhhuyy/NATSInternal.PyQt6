from __future__ import annotations

class CoreException(Exception):
    def __init__(self, errors: dict[str, str]) -> None:
        super()
        self._errors = errors

    def getErrors(self) -> dict[str, str]:
        return self._errors


class OperationException(CoreException):
    def __init__(self, propertyPathElements: list[object], message: str) -> None:
        propertyPath = ""
        for i in range(len(propertyPathElements)):
            element = propertyPathElements[i]
            if isinstance(element, int):
                propertyPath += f"[{element}]"
            else:
                if (i > 0):
                    propertyPath += "." 

                propertyPath += str(element)

        errors = { propertyPath: message }
        super().__init__(errors)

    @staticmethod
    def notFound(propertyPathElements: list[object], displayName: str) -> OperationException:
        return OperationException(propertyPathElements, f"{displayName} không tồn tại.")
    
    @staticmethod
    def duplicated(propertyPathElements: list[object], displayName: str) -> OperationException:
        return OperationException(propertyPathElements, f"{displayName} đã tồn tại.")
