from copy import deepcopy

from .api import CapabilitiesOptions, Capabilities, WindowType, FirefoxOptions, Timeouts, ClientBase
from .common import By
from .element import Element


class Session:
    def __init__(
            self,
            *,
            client: ClientBase,
            capabilities: CapabilitiesOptions | None = None,
            safe_mode: bool = False,
            implicit_timeout: int | None = None,
            headless: bool = False,
            delete_at_exit: bool = True,
    ):
        self._client = client
        self._delete_at_exit = delete_at_exit

        capabilities = deepcopy(capabilities or CapabilitiesOptions())

        if safe_mode:
            capabilities.setdefault("alwaysMatch", Capabilities())
            always_match = capabilities["alwaysMatch"]
            always_match.setdefault("moz:firefoxOptions", FirefoxOptions())
            firefox_options = always_match["moz:firefoxOptions"]
            firefox_options.setdefault("args", [])
            args = firefox_options["args"]
            if "-safe-mode" not in args:
                args.append("-safe-mode")

        if implicit_timeout is not None:
            capabilities.setdefault("alwaysMatch", Capabilities())
            always_match = capabilities["alwaysMatch"]
            always_match.setdefault("timeouts", Timeouts())
            timeouts = always_match["timeouts"]
            timeouts["implicit"] = implicit_timeout

        if headless:
            capabilities.setdefault("alwaysMatch", Capabilities())
            always_match = capabilities["alwaysMatch"]
            always_match.setdefault("moz:firefoxOptions", FirefoxOptions())
            firefox_options = always_match["moz:firefoxOptions"]
            firefox_options.setdefault("args", [])
            args = firefox_options["args"]
            if "-headless" not in args:
                args.append("-headless")

        response = self._client.new_session(capabilities)
        self.session_id = response["sessionId"]
        self.capabilities = response["capabilities"]

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._delete_at_exit:
            self.delete_session()

    def delete_session(self):
        self._client.delete_session(self.session_id)

    def get_timeouts(self):
        return self._client.get_timeouts(self.session_id)

    def navigate_to(self, url: str):
        return self._client.navigate_to(self.session_id, url)

    def get_current_url(self):
        return self._client.get_current_url(self.session_id)

    def back(self):
        return self._client.back(self.session_id)

    def forward(self):
        return self._client.forward(self.session_id)

    def refresh(self):
        return self._client.refresh(self.session_id)

    def get_title(self):
        return self._client.get_title(self.session_id)

    def get_window_handle(self):
        return self._client.get_window_handle(self.session_id)

    def close_window(self):
        return self._client.close_window(self.session_id)

    def switch_to_window(self, handle: str):
        return self._client.switch_to_window(self.session_id, handle)

    def get_window_handles(self):
        return self._client.get_window_handles(self.session_id)

    def new_window(self, type_hint: WindowType):
        return self._client.new_window(self.session_id, type_hint)

    def find_element(self, using: By, value: str):
        using, value = using.to_location_strategy(value)
        element = self._client.find_element(self.session_id, using, value)
        return Element(self._client, self.session_id, element)

    def find_elements(self, using: By, value: str):
        using, value = using.to_location_strategy(value)
        elements = self._client.find_elements(self.session_id, using, value)
        return [
            Element(self._client, self.session_id, element)
            for element in elements
        ]

    def get_page_source(self):
        return self._client.get_page_source(self.session_id)

    def execute_script(self, script: str, args: list | None = None):
        return self._client.execute_script(self.session_id, script, args or [])

    def execute_async_script(self, script: str, args: list | None = None):
        return self._client.execute_async_script(self.session_id, script, args or [])

    def click(self, using: By, value: str):
        element = self.find_element(using, value)
        return element.click()

    def send_keys(self, using: By, value: str, text: str):
        element = self.find_element(using, value)
        return element.send_keys(text)

    def unset_navigator_webdriver(self):
        return self.execute_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)

    def scroll(self, scroll_x: int, scroll_y: int):
        if not isinstance(scroll_x, int) or not isinstance(scroll_y, int):
            raise TypeError
        return self.execute_script(f"window.scroll({scroll_x}, {scroll_y});")
