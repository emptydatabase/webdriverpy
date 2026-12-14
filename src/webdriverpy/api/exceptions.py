from typing import Any, ClassVar, TypedDict, NotRequired, TypeGuard


class ExceptionResponse(TypedDict):
    error: str
    message: NotRequired[str]


exceptions: dict[str, type[WebDriverException]] = {}


class WebDriverException(Exception):
    error: ClassVar[str]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        exceptions[cls.error] = cls

    def __init__(self, response: ExceptionResponse):
        super().__init__(response)
        self.response = response

    def __repr__(self) -> str:
        if message := self.response.get("message"):
            return message
        else:
            return self.response["error"]


class NoSuchElement(WebDriverException):
    error = "no such element"


class ElementNotInteractable(WebDriverException):
    error = "element not interactable"


class ElementClickIntercepted(WebDriverException):
    error = "element click intercepted"


class StaleElementReference(WebDriverException):
    error = "stale element reference"


class JavascriptError(WebDriverException):
    error = "javascript error"


class InvalidArgument(WebDriverException):
    error = "invalid argument"


def is_exception(value: Any) -> TypeGuard[ExceptionResponse]:
    return isinstance(value, dict) and "error" in value


def build_exception(value: ExceptionResponse):
    exc = exceptions.get(value["error"], WebDriverException)
    return exc(value)
