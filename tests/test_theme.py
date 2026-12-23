"""The theme control is client-side, including on re-rendered exercise steps."""

from playwright.sync_api import expect


def test_theme_keyboard_persistence_and_work(server, local_page):
    page = local_page
    page.emulate_media(color_scheme="light")
    page.goto(server + "/reference/svd")
    switch = page.get_by_role("switch", name="Dark mode")
    expect(switch).to_have_attribute("aria-checked", "false")
    light = page.locator("body").evaluate("el => getComputedStyle(el).backgroundColor")
    switch.click()
    expect(switch).to_have_attribute("aria-checked", "true")
    assert page.locator(".primary-link").first.evaluate("""el =>
        getComputedStyle(el).backgroundColor === getComputedStyle(document.documentElement).getPropertyValue('--pine').trim().replace(
            /^#(..)(..)(..)$/, (_,r,g,b) => 'rgb(' + [r,g,b].map(x => parseInt(x,16)).join(', ') + ')')
    """)
    page.get_by_role("button", name="Mix question types", exact=True).click()
    expect(page.locator(".task-text")).to_be_visible()
    expect(switch).to_have_attribute("aria-checked", "true")
    assert page.locator("body").evaluate("el => getComputedStyle(el).backgroundColor") != light
    page.get_by_text("Optional scratchpad").click()
    page.get_by_label("Scratchpad").fill("keep my working")
    switch.press("Space")
    expect(switch).to_have_attribute("aria-checked", "false")
    expect(page.get_by_label("Scratchpad")).to_have_value("keep my working")
    switch.press("ArrowRight")
    expect(switch).to_have_attribute("aria-checked", "true")
    switch.press("Enter")
    expect(switch).to_have_attribute("aria-checked", "false")
    page.emulate_media(color_scheme="dark")
    page.reload()
    expect(switch).to_have_attribute("aria-checked", "false")


def test_theme_drag_and_reduced_motion(server, local_page):
    page = local_page
    page.emulate_media(color_scheme="dark", reduced_motion="reduce")
    page.set_viewport_size({"width": 320, "height": 740})
    page.goto(server + "/session")
    switch = page.get_by_role("switch", name="Dark mode")
    expect(switch).to_have_attribute("aria-checked", "true")
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    assert abs(page.locator(".brand").bounding_box()["y"] - switch.bounding_box()["y"]) < 16
    expect(switch.locator(".theme-thumb")).to_have_css("transition-duration", "0s")
    box = switch.bounding_box()
    for before, after in ((.75, .25), (.25, .75)):
        y = box["y"] + box["height"]/2
        page.mouse.move(box["x"] + box["width"]*before, y)
        page.mouse.down()
        page.mouse.move(box["x"] + box["width"]*after, y, steps=6)
        page.mouse.up()
        expect(switch).to_have_attribute("aria-checked", "true" if after > .5 else "false")
    page.get_by_role("button", name="Start 10 minutes").click()
    expect(page.locator(".masthead")).to_be_visible()
    page.get_by_role("button", name="Hint", exact=True).click()
    expect(page.locator(".hint")).to_be_visible()
    expect(switch).to_have_attribute("aria-checked", "true")
    switch.click()
    expect(switch).to_have_attribute("aria-checked", "false")
