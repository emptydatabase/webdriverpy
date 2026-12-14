from enum import Enum
from typing import TypedDict, Literal

ELEMENT_UUID = "element-6066-11e4-a52e-4f735466cecf"
WindowType = Literal["tab", "window"]


class LocationStrategy(Enum):
    CSS = "css selector"
    LINK_TEXT = "link text"
    PARTIAL_LINK_TEXT = "partial link text"
    TAG_NAME = "tag name"
    XPATH = "xpath"


HTMLElement = TypedDict("HTMLElement", {
    "element-6066-11e4-a52e-4f735466cecf": str
})


class Timeouts(TypedDict, total=False):
    implicit: int


class FirefoxOptions(TypedDict, total=False):
    args: list[str]


Capabilities = TypedDict("Capabilities", {
    "timeouts": Timeouts,
    "moz:firefoxOptions": FirefoxOptions,
}, total=False)


class CapabilitiesOptions(TypedDict, total=False):
    alwaysMatch: Capabilities


class StatusResponse(TypedDict):
    ready: bool
    message: str


class NewSessionResponse(TypedDict):
    sessionId: str
    capabilities: Capabilities


class NewWindowResponse(TypedDict):
    handle: str
    type: WindowType
