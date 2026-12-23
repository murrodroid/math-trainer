from playwright.sync_api import expect


def test_home_to_topic(server, local_page):
    page = local_page
    page.goto(server)
    expect(page.get_by_role("heading", name="Choose a topic")).to_be_visible()
    page.get_by_text("Browse topics by field").click()
    expect(page.get_by_role("link", name="Backpropagation", exact=True)).not_to_be_visible()
    page.get_by_role("link", name="Projections & PCA", exact=True).click()
    expect(page.get_by_role("heading", name="Projections & PCA")).to_be_visible()
    page.get_by_role("button", name="Guided drill", exact=True).click()
    expect(page.get_by_text("What is the variance", exact=False)).to_be_visible()
    assert page.url == server + "/practice"
    expect(page.get_by_role("textbox", name="Scratchpad")).not_to_be_visible()
    page.get_by_role("button", name="End session").click()
    page.get_by_role("link", name="Choose a topic").click()
    page.get_by_role("searchbox").fill("Online updates")
    page.get_by_role("button", name="Online updates", exact=True).click()
    page.get_by_role("button", name="Guided scenario").click()
    expect(page.get_by_text("Compare the weight changes", exact=False)).to_be_visible()
    page.get_by_role("button", name="Type here").click()
    expect(page.get_by_role("textbox", name="Scratchpad")).to_be_visible()


def test_catalog_mobile(server, local_page):
    page = local_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(server)
    page.get_by_role("searchbox").fill("not in the bank")
    expect(page.get_by_text("No matching topics")).to_be_visible()
    page.get_by_role("searchbox").fill("weight")
    page.get_by_role("button", name="Weighted regression", exact=True).click()
    expect(page.get_by_role("heading", name="Weighted regression")).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.get_by_role("button", name="Guided scenario", exact=True).click()
    expect(page.get_by_text("Write the loss", exact=False)).to_be_visible()
    assert page.evaluate("document.body.scrollWidth <= innerWidth")


def test_learn_retry_and_paper(server, local_page):
    page = local_page
    page.goto(server + "/learn")
    page.get_by_role("button", name="Machine learning", exact=True).click()
    page.get_by_role("button", name="Backpropagation", exact=True).click()
    expect(page.get_by_text("Worked example", exact=True)).to_be_visible(timeout=2500)
    assert page.get_by_role("math").count()
    assert "The two paths give" not in page.content()
    expect(page.locator("button.choice").first).not_to_be_visible()
    page.get_by_text("Check your understanding", exact=True).click()
    page.locator("button.choice").first.click()
    expect(page.get_by_role("status")).to_contain_text("The output errors")
    page.get_by_role("button", name="Try again").click()
    page.locator("button.choice").nth(1).click()
    expect(page.get_by_role("status")).to_contain_text("The two paths give")
    page.get_by_role("button", name="Guided drill", exact=True).click()
    expect(page.get_by_text("One hidden value", exact=False)).to_be_visible()
    page.get_by_role("button", name="I’m stuck").click()
    page.get_by_role("button", name="Compare", exact=True).click()
    page.get_by_role("button", name="Continue", exact=True).click()
    page.get_by_role("button", name="I’m stuck").click()
    page.get_by_role("button", name="Compare", exact=True).click()
    page.get_by_role("button", name="Continue", exact=True).click()
    page.get_by_role("button", name="Try again").click()
    expect(page.get_by_text("One hidden value", exact=False)).to_be_visible()
    expect(page.get_by_role("button", name="Hint", exact=True)).to_be_visible()


def test_probability_discovers_concept(server, local_page):
    page = local_page
    page.goto(server)
    page.get_by_text("Browse topics by field").click()
    page.get_by_role("combobox").first.click()
    page.get_by_role("option", name="Probability and statistics", exact=True).click()
    expect(page.get_by_role("link", name="Weighted regression", exact=True)).to_be_visible(timeout=1200)
