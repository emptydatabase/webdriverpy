from .api import ClientBase
from .element import Element


class Client(ClientBase):
    def __init__(
            self,
            base_url: str | None = None,
            timeout: float | None = None,
    ):
        super().__init__(
            base_url=base_url,
            timeout=timeout,
            json_default=json_default
        )


def json_default(obj):
    if isinstance(obj, Element):
        return obj.json()
    else:
        return obj
