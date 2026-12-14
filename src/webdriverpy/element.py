from .api import ClientBase, HTMLElement, ELEMENT_UUID
from .common import By


class Element:
    def __init__(self, client: ClientBase, session_id: str, element: HTMLElement):
        self._client = client
        self._session_id = session_id
        self._element = element
        self._element_id = element[ELEMENT_UUID]

    def element_id(self):
        return self._element_id

    def json(self):
        return self._element

    def find_element(self, using: By, value: str):
        using, value = using.to_location_strategy(value)
        element = self._client.find_element_from_element(self._session_id, self._element_id, using, value)
        return Element(self._client, self._session_id, element)

    def find_elements(self, using: By, value: str):
        using, value = using.to_location_strategy(value)
        elements = self._client.find_elements_from_element(self._session_id, self._element_id, using, value)
        return [
            Element(self._client, self._session_id, element)
            for element in elements
        ]

    def get_attribute(self, name: str):
        return self._client.get_element_attribute(self._session_id, self._element_id, name)

    def get_text(self) -> str:
        return self._client.get_element_text(self._session_id, self._element_id)

    def is_enabled(self) -> bool:
        return self._client.is_element_enabled(self._session_id, self._element_id)

    def click(self):
        return self._client.element_click(self._session_id, self._element_id)

    def send_keys(self, text: str):
        return self._client.element_send_keys(self._session_id, self._element_id, text)

    def take_screenshot(self):
        return self._client.take_element_screenshot(self._session_id, self._element_id)
