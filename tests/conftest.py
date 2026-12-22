import os
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from urllib.parse import urlparse

import pytest
from playwright.sync_api import sync_playwright


@contextmanager
def running_server(db):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    command = [sys.executable, "-m", "math_trainer.app", "--no-browser", "--port", str(port),
               "--db", str(db)]
    env = {**os.environ, "NICEGUI_SCREEN_TEST_PORT": str(port)}
    with subprocess.Popen(command, env=env) as process:
        try:
            for _ in range(150):
                if process.poll() is not None:
                    pytest.fail("Practice server exited before startup")
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=.2):
                        break
                except OSError:
                    time.sleep(.1)
            else:
                pytest.fail("Practice server did not start")
            yield f"http://127.0.0.1:{port}"
        finally:
            process.terminate()
            process.wait(timeout=10)


@pytest.fixture
def server(tmp_path):
    with running_server(tmp_path / "practice.db") as url:
        yield url


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        yield browser
        browser.close()


@pytest.fixture
def local_page(browser):
    page = browser.new_page()
    external = []

    def local_only(route):
        if urlparse(route.request.url).hostname != "127.0.0.1":
            external.append(route.request.url)
            route.abort()
        else:
            route.continue_()

    page.route("**/*", local_only)
    yield page
    page.close()
    assert not external
