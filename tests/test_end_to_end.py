from playwright.sync_api import expect

from conftest import running_server


def test_restart_after_hint(tmp_path, local_page):
    path = tmp_path / "learning.db"
    page = local_page
    with running_server(path) as server:
        page.goto(server)
        page.get_by_role("button", name="Start 10 minutes").click()
        page.get_by_role("button", name="Type here").click()
        page.get_by_label("Scratchpad").fill("a private note")
        page.get_by_role("button", name="Hint", exact=True).click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()
        page.goto("about:blank")
    with running_server(path) as server:
        page.goto(server)
        page.get_by_role("button", name="Resume").click()
        expect(page.get_by_text("Where does", exact=False)).to_be_visible()
        page.get_by_role("button", name="Type here").click()
        expect(page.get_by_label("Scratchpad")).to_have_value("")
        assert b"a private note" not in path.read_bytes()
        page.get_by_role("button", name="End session").click()
        expect(page.get_by_role("button", name="Start 10 minutes")).to_be_visible()
