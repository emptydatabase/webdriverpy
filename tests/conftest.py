from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from webdriverpy import Geckodriver, Session

ROOT = Path(__file__).parent
HTML_ROOT = (ROOT / "html").resolve()


@pytest.fixture(scope="package")
def driver():
    with (
        TemporaryDirectory(dir=ROOT) as profile,
        Geckodriver(
            profile_root=profile,
            ready_timeout=10,
            client_timeout=10,
            close_timeout=10,
            headless=True
        ) as instance
    ):
        yield instance


@pytest.fixture
def session(driver):
    with Session(
            client=driver.client,
            delete_at_exit=False,
            headless=True,
    ) as instance:
        yield instance


def html_path(name: str):
    return "file://" + str(HTML_ROOT / f"{name}.html")
