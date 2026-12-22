"""Stop the real local server the way an interactive terminal does."""

import os
import signal
import socket
import subprocess
import sys
import time
from contextlib import contextmanager

from playwright.sync_api import expect


@contextmanager
def terminal_app(db):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    command = [sys.executable, "-m", "math_trainer.app", "--no-browser", "--port", str(port),
               "--db", str(db)]
    env = dict(os.environ, PYTHONUNBUFFERED="1", NICEGUI_SCREEN_TEST_PORT=str(port))
    env.pop("PYTEST_CURRENT_TEST", None)
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                          env=env) as server:
        try:
            for _ in range(150):
                if server.poll() is not None:
                    raise AssertionError(server.stdout.read())
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=.2):
                        break
                except OSError:
                    time.sleep(.1)
            else:
                raise AssertionError("Server did not start")
            yield f"http://127.0.0.1:{port}"
            server.send_signal(signal.SIGINT)
            output, _ = server.communicate(timeout=10)
            assert server.returncode == 0, output
            assert "Traceback" not in output and "KeyboardInterrupt" not in output, output
            assert "Ctrl+C" in output and "Progress saved" in output
        finally:
            if server.poll() is None:
                server.terminate()
                server.wait(timeout=10)


def test_close_with_ctrl_c(tmp_path, local_page):
    path = tmp_path / "terminal.db"
    page = local_page
    with terminal_app(path) as server:
        page.goto(server + "/session")
        page.get_by_role("button", name="Start 10 minutes").click()
        page.get_by_role("button", name="Hint", exact=True).click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()
    with terminal_app(path) as server:
        page.goto(server)
        page.get_by_role("button", name="Resume", exact=True).click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()


def test_quiz_and_lesson_across_interrupts(tmp_path, local_page):
    path = tmp_path / "guidance.db"
    page = local_page
    with terminal_app(path) as server:
        page.goto(server + "/learn/backpropagation")
        page.locator("button.choice").nth(1).click()
        expect(page.get_by_role("status")).to_contain_text("Correct.")
        page.goto(server + "/quizzes/event-dependence")
        page.get_by_text("Optional scratchpad").click()
        page.get_by_label("Scratchpad").fill("sensitive working")
        page.get_by_role("button", name="Show choices").click()
        page.locator("button.choice").first.click()
        expect(page.get_by_role("status")).to_contain_text("Try again")
    with terminal_app(path) as server:
        page.goto(server)
        page.get_by_role("link", name="Resume quiz").click()
        expect(page.get_by_role("status")).to_contain_text("Try again")
        page.get_by_text("Optional scratchpad").click()
        expect(page.get_by_label("Scratchpad")).to_have_value("")
        page.locator("button.choice").nth(1).click()
        expect(page.get_by_text("Correct after a retry.", exact=True)).to_be_visible()
        page.get_by_role("button", name="Next question").click()
        page.get_by_label("Your answer").fill("12345.654321")
        page.get_by_role("button", name="Check answer").click()
        expect(page.get_by_role("status")).to_contain_text("Try again")
        page.get_by_role("button", name="Compare on paper").click()
        expect(page.get_by_text("Explanation", exact=True)).to_be_visible()
    with terminal_app(path) as server:
        page.goto(server + "/quizzes/event-dependence")
        expect(page.get_by_text("Question 2 of 3")).to_be_visible()
        expect(page.get_by_text("Explanation", exact=True)).to_be_visible()
        page.get_by_role("button", name="Next question").click()
        page.get_by_role("button", name="Compare on paper").click()
        page.get_by_role("button", name="See results").click()
        expect(page.get_by_text("0 of 2 correct on the first try")).to_be_visible()
        expect(page.get_by_text("1 after a retry · 1 missed · 1 compared on paper")).to_be_visible()
        page.reload()
        expect(page.get_by_text("0 of 2 correct on the first try")).to_be_visible()
        page.goto(server + "/learn/backpropagation")
        expect(page.get_by_text("Check passed", exact=False)).to_be_visible()
        assert not page.get_by_role("slider").count()
        page.goto(server + "/quizzes")
        expect(page.get_by_text("1 of 80 quizzes complete", exact=False)).to_be_visible()
    data = path.read_bytes()
    assert b"sensitive working" not in data and b"12345.654321" not in data
