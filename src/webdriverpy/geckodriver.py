import time
from contextlib import suppress
from subprocess import Popen, TimeoutExpired
from types import TracebackType
from typing import IO, Any
from urllib.error import URLError

from .client import Client


class Geckodriver:
    def __init__(
            self,
            *,
            binary: str | None = None,
            host: str | None = None,
            port: int | None = None,
            profile_root: str | None = None,
            headless: bool = False,
            stdin: int | IO[Any] | None = None,
            stdout: int | IO[Any] | None = None,
            client_timeout: float | None = None,
            ready_timeout: float | None = None,
            close_timeout: float | None = None,
    ):
        self.binary = binary or "geckodriver"
        self.host = host or "127.0.0.1"
        self.port = port or 4444
        args = [
            self.binary,
            "--host", self.host,
            "--port", str(self.port)
        ]
        if profile_root:
            args.extend(["--profile-root", profile_root])
        self._process = Popen(args, stdin=stdin, stdout=stdout)
        self.client = Client(
            base_url=f"http://{self.host}:{self.port}",
            timeout=client_timeout,
        )
        self._wait(ready_timeout)
        self._close_timeout = close_timeout

    def __enter__(self):
        return self

    def __exit__(self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: TracebackType | None):
        self.close()

    def _wait(self, timeout: float | None = None):
        start = time.monotonic()
        while self.running():
            with suppress(URLError):
                response = self.client.status()
                if response["ready"]:
                    break
            if timeout and time.monotonic() - start > timeout:
                raise TimeoutError

    def close(self, timeout: float | None = None):
        if timeout is None:
            timeout = self._close_timeout
        if self.running():
            self._process.terminate()
            try:
                self._process.wait(timeout)
            except TimeoutExpired:
                self._process.kill()

    def running(self):
        return self._process.poll() is None
