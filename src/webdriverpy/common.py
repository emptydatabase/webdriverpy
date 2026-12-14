from enum import Enum, auto

from .api import LocationStrategy


class By(Enum):
    CSS = auto()
    LINK_TEXT = auto()
    PARTIAL_LINK_TEXT = auto()
    TAG_NAME = auto()
    XPATH = auto()
    ID = auto()
    CLASS = auto()

    def to_location_strategy(self, value: str) -> tuple[LocationStrategy, str]:
        if location_strategy := _by_to_location_strategy.get(self):
            return location_strategy, value
        elif self is By.ID:
            return LocationStrategy.CSS, f"#{value}"
        elif self is By.CLASS:
            return LocationStrategy.CSS, f".{value}"
        else:
            raise RuntimeError(f"Unexpected enum: By.{self.name}")


_by_to_location_strategy = {
    By.CSS: LocationStrategy.CSS,
    By.LINK_TEXT: LocationStrategy.LINK_TEXT,
    By.PARTIAL_LINK_TEXT: LocationStrategy.PARTIAL_LINK_TEXT,
    By.TAG_NAME: LocationStrategy.TAG_NAME,
    By.XPATH: LocationStrategy.XPATH,
}
