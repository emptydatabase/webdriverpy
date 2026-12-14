import json
import urllib.request
from collections.abc import Callable
from json import JSONDecodeError
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request

from .exceptions import is_exception, build_exception
from .types import CapabilitiesOptions, NewSessionResponse, WindowType, NewWindowResponse, HTMLElement, \
    StatusResponse, Timeouts, LocationStrategy


class ClientBase:
    def __init__(
            self,
            base_url: str | None = None,
            timeout: float | None = None,
            json_default: Callable | None = None,
    ):
        self._base_url = base_url or "http://127.0.0.1:4444"
        self._timeout = timeout or 10
        self._json_default = json_default

    def _request(
            self,
            method: str,
            endpoint: str,
            params: dict[str, Any] | None = None,
    ) -> Any:
        url = f"{self._base_url}{endpoint}"
        if params is not None:
            data = json.dumps(params, default=self._json_default).encode()
        elif method == "POST":
            data = b"{}"
        else:
            data = None
        try:
            with urllib.request.urlopen(Request(
                    method=method,
                    url=url,
                    data=data,
                    headers={
                        "Content-Type": "application/json"
                    },
            ), timeout=self._timeout) as response:
                content = response.read()
        except HTTPError as response:
            content = response.read()
        try:
            result = json.loads(content)
            value = result["value"]
        except JSONDecodeError:
            value = {
                "error": content.decode()
            }
        if is_exception(value):
            raise build_exception(value)
        return value

    def new_session(self, capabilities_options: CapabilitiesOptions) -> NewSessionResponse:
        return self._request("POST", "/session", {
            "capabilities": capabilities_options
        })

    def delete_session(self, session_id: str):
        self._request("DELETE", f"/session/{session_id}")

    def status(self) -> StatusResponse:
        return self._request("GET", "/status")

    def get_timeouts(self, session_id: str) -> Timeouts:
        return self._request("GET", f"/session/{session_id}/timeouts")

    def navigate_to(self, session_id: str, url: str):
        return self._request("POST", f"/session/{session_id}/url", {"url": url})

    def get_current_url(self, session_id: str) -> str:
        return self._request("GET", f"/session/{session_id}/url")

    def back(self, session_id: str):
        return self._request("POST", f"/session/{session_id}/back")

    def forward(self, session_id: str):
        return self._request("POST", f"/session/{session_id}/forward")

    def refresh(self, session_id: str):
        return self._request("POST", f"/session/{session_id}/refresh")

    def get_title(self, session_id: str) -> str:
        return self._request("GET", f"/session/{session_id}/title")

    def get_window_handle(self, session_id: str) -> str:
        return self._request("GET", f"/session/{session_id}/window")

    def close_window(self, session_id: str):
        return self._request("DELETE", f"/session/{session_id}/window")

    def switch_to_window(self, session_id: str, handle: str):
        return self._request("POST", f"/session/{session_id}/window", {"handle": handle})

    def get_window_handles(self, session_id: str) -> list[str]:
        return self._request("GET", f"/session/{session_id}/window/handles")

    def new_window(self, session_id: str, type_hint: WindowType) -> NewWindowResponse:
        return self._request("POST", f"/session/{session_id}/window/new", {"type": type_hint})

    def find_element(self, session_id: str, using: LocationStrategy, value: str) -> HTMLElement:
        return self._request("POST", f"/session/{session_id}/element", {
            "using": using.value,
            "value": value
        })

    def find_elements(self, session_id: str, using: LocationStrategy, value: str) -> list[HTMLElement]:
        return self._request("POST", f"/session/{session_id}/elements", {
            "using": using.value,
            "value": value
        })

    def find_element_from_element(self, session_id: str, element_id: str, using: LocationStrategy, value: str) -> HTMLElement:
        return self._request("POST", f"/session/{session_id}/element/{element_id}/element", {
            "using": using.value,
            "value": value
        })

    def find_elements_from_element(self, session_id: str, element_id: str, using: LocationStrategy, value: str) -> list[HTMLElement]:
        return self._request("POST", f"/session/{session_id}/element/{element_id}/elements", {
            "using": using.value,
            "value": value
        })

    def get_element_attribute(self, session_id: str, element_id: str, name: str) -> str:
        return self._request("GET", f"/session/{session_id}/element/{element_id}/attribute/{name}")

    def get_element_text(self, session_id: str, element_id: str) -> str:
        return self._request("GET", f"/session/{session_id}/element/{element_id}/text")

    def is_element_enabled(self, session_id: str, element_id: str) -> bool:
        return self._request("GET", f"/session/{session_id}/element/{element_id}/enabled")

    def element_click(self, session_id: str, element_id: str):
        return self._request("POST", f"/session/{session_id}/element/{element_id}/click")

    def element_send_keys(self, session_id: str, element_id: str, text: str):
        return self._request("POST", f"/session/{session_id}/element/{element_id}/value", {"text": text})

    def get_page_source(self, session_id: str) -> str | None:
        return self._request("GET", f"/session/{session_id}/source")

    def execute_script(self, session_id: str, script: str, args: list) -> Any:
        return self._request("POST", f"/session/{session_id}/execute/sync", {"script": script, "args": args})

    def execute_async_script(self, session_id: str, script: str, args: list) -> Any:
        return self._request("POST", f"/session/{session_id}/execute/async", {"script": script, "args": args})

    def take_element_screenshot(self, session_id: str, element_id: str) -> str:
        return self._request("GET", f"/session/{session_id}/element/{element_id}/screenshot")
