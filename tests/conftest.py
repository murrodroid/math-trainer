import os
import signal
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from tempfile import TemporaryFile
from urllib.parse import urlparse

import pytest
from playwright.sync_api import sync_playwright


@contextmanager
def running_server(db=None, *, guest_home=None):
    assert (db is None) != (guest_home is None)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    command = [sys.executable, "-m", "math_trainer.app", "--no-browser", "--port", str(port)]
    env = dict(os.environ, PYTHONUNBUFFERED="1")
    if guest_home is not None:
        command.append("--guest")
        env.update(HOME=str(guest_home), TMPDIR=str(guest_home))
    else:
        command.extend(["--db", str(db)])
    env.pop("PYTEST_CURRENT_TEST", None)  # Exercise the normal terminal startup and shutdown.
    with TemporaryFile(mode="w+") as log, subprocess.Popen(
            command, env=env, stdout=log, stderr=subprocess.STDOUT) as process:
        try:
            for _ in range(150):
                if process.poll() is not None:
                    log.seek(0)
                    pytest.fail(log.read())
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=.2):
                        break
                except OSError:
                    time.sleep(.1)
            else:
                pytest.fail("Practice server did not start")
            yield f"http://127.0.0.1:{port}"
        finally:
            if process.poll() is None:
                process.send_signal(signal.SIGINT)
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
                    raise
        log.seek(0)
        output = log.read()
        assert process.returncode == 0, output
        assert "Traceback" not in output and "KeyboardInterrupt" not in output, output
        assert "Ctrl+C" in output, output
        if guest_home is not None:
            assert "Guest progress discarded" in output and "Progress saved" not in output, output
        else:
            assert "Progress saved" in output, output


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
    context = browser.new_context()
    page = context.new_page()
    external = []

    def local_only(route):
        if urlparse(route.request.url).hostname != "127.0.0.1":
            external.append(route.request.url)
            route.abort()
        else:
            route.continue_()

    context.route("**/*", local_only)
    try:
        yield page
        # A URL can change before NiceGUI finishes serving the new page's assets.
        # Let those requests finish before disconnecting Chromium from the server.
        for tab in context.pages:
            tab.wait_for_load_state("networkidle", timeout=5000)
    finally:
        context.close()
    assert not external
