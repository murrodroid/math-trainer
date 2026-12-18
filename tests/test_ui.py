import os
import re
import socket
import subprocess
import sys
import time
from urllib.parse import urlparse

import pytest
from playwright.sync_api import expect, sync_playwright


@pytest.fixture(scope="module")
def server():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    command = [sys.executable, "-m", "math_trainer.app", "--no-browser", "--port", str(port)]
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
            yield f"http://127.0.0.1:{port}/practice"
        finally:
            process.terminate()
            process.wait(timeout=10)


@pytest.fixture(scope="module")
def browser(server):
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        yield browser
        browser.close()


@pytest.fixture
def page(browser, server):
    page = browser.new_page()
    external = []

    def local_only(route):
        if urlparse(route.request.url).hostname != "127.0.0.1":
            external.append(route.request.url)
            route.abort()
        else:
            route.continue_()

    page.route("**/*", local_only)
    page.goto(server)
    expect(button(page, "I have an answer")).to_be_visible()
    yield page
    page.close()
    assert not external


def button(page, name):
    return page.get_by_role("button", name=name, exact=True)


def check_hidden(page):
    body = page.locator("body")
    text = " ".join((page.url, page.title(), body.inner_text(), body.aria_snapshot(),
                     body.inner_html()))
    assert not re.search(r"Wiener|normal equations|\bLMS\b|least mean squares|MMSE|"
                         r"filter-fit|02471|0\.333|Removing it raises", text, re.I)


def decisions(page):
    button(page, "I have an answer").click()
    expect(page.get_by_text("Can the stored", exact=False)).to_be_visible()
    check_hidden(page)
    button(page, "I have an answer").click()
    expect(button(page, "Compare")).to_be_visible()
    check_hidden(page)
    button(page, "Compare").click()
    button(page, "Met the criteria").click()
    expect(page.get_by_text("fixed Wiener", exact=False)).to_be_visible()
    button(page, "Met the criteria").click()


def test_paper_round(page):
    check_hidden(page)
    assert not page.locator("textarea:visible").count()
    page.keyboard.press("Tab")
    expect(page.locator("button:focus")).to_have_count(1)
    decisions(page)
    button(page, "I have an answer").focus()
    page.keyboard.press("Enter")
    button(page, "Compare").click()
    expect(page.locator("math").filter(has_text="J=1−2w1+2w12+2w1w2")).to_be_visible()
    button(page, "Met the criteria").click()
    button(page, "I have an answer").click()
    button(page, "Compare").click()
    button(page, "Met the criteria").click()
    expect(page.get_by_text("Independent", exact=True)).to_have_count(4)
    for phase in ("Goal", "Method", "Work", "Meaning"):
        expect(page.get_by_text(phase, exact=True)).to_be_visible()
    expect(page.get_by_text("02471", exact=False).first).to_be_visible()


def test_switch_mode(page):
    page.set_viewport_size({"width": 375, "height": 800})
    button(page, "Type here").click()
    draft = page.get_by_role("textbox", name="Scratchpad")
    markup = '<img src=x onerror="window.executed=true">'
    draft.fill(markup)
    button(page, "On paper").click()
    expect(draft).not_to_be_visible()
    button(page, "Type here").click()
    expect(draft).to_have_value(markup)
    for text in ("Where does", "Which power"):
        button(page, "Hint").click()
        expect(page.get_by_text(text, exact=False)).to_be_visible()
        check_hidden(page)
        expect(draft).to_have_value(markup)
    assert not page.evaluate("window.executed")
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    button(page, "I have an answer").click()
    expect(draft).to_have_value("")
    for text in ("Which inputs", "What kinds"):
        button(page, "Hint").click()
        expect(page.get_by_text(text, exact=False)).to_be_visible()
        check_hidden(page)
    button(page, "I have an answer").click()
    button(page, "Compare").click()
    expect(draft).to_have_value(markup)
    assert not page.evaluate("window.executed")
    page.reload()
    button(page, "Type here").click()
    expect(draft).to_have_value("")


def test_numeric_retry(page):
    decisions(page)
    number = page.get_by_role("textbox", name=re.compile("Minimum average cost"))
    for value, message in [("1/3", "decimal"), ("0.1", "Try again"), ("0,333", "Within tolerance")]:
        number.fill(value)
        button(page, "Check number").click()
        expect(page.get_by_role("status")).to_contain_text(message)
        assert "0.333" not in page.locator("body").inner_text()
    button(page, "Compare").click()
    button(page, "Met the criteria").click()
    button(page, "I’m stuck").click()
    button(page, "Compare").click()
    button(page, "Continue").click()
    expect(page.get_by_text("Assisted", exact=True)).to_be_visible()
    expect(page.get_by_text("Missed", exact=True)).to_be_visible()
    expect(page.get_by_text("Earliest difficulty", exact=False)).to_contain_text("Work")


def test_revisit_after_hint(page):
    button(page, "Hint").click()
    expect(page.get_by_text("Where does", exact=False)).to_be_visible()
    decisions(page)
    page.get_by_text("Earlier comparisons", exact=True).click()
    expect(page.get_by_text("Goal · Assisted", exact=True)).to_be_visible()
    expect(page.get_by_text("Method · Independent", exact=True)).to_be_visible()
    expect(page.get_by_text("fixed Wiener", exact=False)).to_be_visible()
    assert "Expansion gives" not in page.locator("body").inner_text()
    assert "Removing it raises" not in page.locator("body").inner_text()
    expect(button(page, "Met the criteria")).to_have_count(0)


def test_reveal_after_failed_retry(page):
    decisions(page)
    number = page.get_by_role("textbox", name=re.compile("Minimum average cost"))
    for value, message in [("0.1", "Outside tolerance"), ("", "Enter a number"), ("n/a", "decimal")]:
        number.fill(value)
        button(page, "Check number").click()
        status = page.get_by_role("status")
        expect(status).to_contain_text(message)
        assert "I have an answer" not in status.inner_text()
        assert "Compare" in status.inner_text() and "missed" in status.inner_text()
    button(page, "Compare").click()
    expect(page.get_by_text("This stage counts as missed.")).to_be_visible()
