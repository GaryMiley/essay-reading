import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa" / "playwright-runtime"))
from playwright.sync_api import sync_playwright, expect

CHROME = Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe"
MAP = json.loads((ROOT / "source_map.json").read_text(encoding="utf-8"))
errors = []
network = []


def capture_errors(page):
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda request: network.append(request.url) if request.url.startswith(("http:", "https:")) else None)


def jump(page, selector, target):
    page.locator(selector).first.click()
    expect(page).to_have_url(re.compile("#" + target + "$"))
    pos = page.locator("#" + target).evaluate("(el) => el.getBoundingClientRect().top")
    assert -2 <= pos < page.viewport_size["height"], (target, pos)


def geometry(page, mobile):
    a = page.locator("#S005 .zh").bounding_box()
    b = page.locator("#S005 .en").bounding_box()
    if mobile:
        assert abs(a["x"] - b["x"]) < 2 and a["y"] + a["height"] <= b["y"], (a, b)
    else:
        assert a["x"] + a["width"] <= b["x"] + 2 and abs(a["y"] - b["y"]) < 2, (a, b)
    assert page.evaluate("document.documentElement.scrollWidth === document.documentElement.clientWidth"), "Document horizontal overflow"


def zoom(page, selector, title):
    button = page.locator(selector)
    button.click()
    expect(page.locator("#image-viewer")).to_be_visible()
    expect(page.locator("#image-title")).to_contain_text(title)
    assert page.locator("#image-large").evaluate("img => img.complete && img.naturalWidth > 0 && img.src.startsWith('data:')")
    page.keyboard.press("Escape")
    expect(page.locator("#image-viewer")).to_be_hidden()
    expect(button).to_be_focused()


import re
with tempfile.TemporaryDirectory(prefix="paper-offline-") as folder, sync_playwright() as p:
    standalone = Path(folder) / "reader.html"
    shutil.copyfile(ROOT / "reader.html", standalone)
    browser = p.chromium.launch(executable_path=str(CHROME), headless=True, args=["--disable-background-networking"])
    ctx = browser.new_context(offline=True, viewport={"width": 1440, "height": 1000})
    desktop = ctx.new_page()
    capture_errors(desktop)
    desktop.goto(standalone.as_uri(), wait_until="load")
    expect(desktop.locator("#S005 .zh")).to_be_visible()
    expect(desktop.locator("#S005 .en")).to_be_visible()
    geometry(desktop, mobile=False)
    assert desktop.locator("article.unit").count() == 39
    assert desktop.locator("article.reference").count() == 61
    assert desktop.locator(".paper-figure").count() == 6
    assert desktop.locator(".equation").count() == 2
    assert desktop.locator(".interpretation").count() == 22
    assert desktop.locator("[data-pdf-page]").count() == 11
    assert desktop.locator("math[display=block]").count() == 3
    assert desktop.locator("math").count() > 700
    assert desktop.locator(".paper-figure img").evaluate_all(
        "items => items.every(img => img.complete && img.naturalWidth > 0 && img.src.startsWith('data:'))")
    assert desktop.locator("a[href^='#']").evaluate_all(
        "items => items.every(a => document.getElementById(a.hash.slice(1)))")
    expect(desktop.locator("#current-page")).to_have_text("PDF p.1")
    desktop.screenshot(path=ROOT / "qa" / "reader-desktop.png")
    jump(desktop, '[data-pdf-page="8"]', "S042")
    assert desktop.locator('[data-pdf-page="8"]').get_attribute("aria-current") == "location"
    jump(desktop, '.toc a[href="#chapter-16"]', "chapter-16")
    desktop.locator("#S044").evaluate("el => el.scrollIntoView()")
    for mode, visible, hidden in [("zh", ".zh", ".en"), ("en", ".en", ".zh")]:
        desktop.locator(f'[data-mode-button="{mode}"]').click()
        expect(desktop.locator("#S044 " + visible)).to_be_visible()
        expect(desktop.locator("#S044 " + hidden)).to_be_hidden()
        box = desktop.locator("#S044").bounding_box()
        assert -box["height"] + 45 < box["y"] < 500, (mode, box)
    expect(desktop.locator("#R001 .zh-only")).to_be_hidden()
    expect(desktop.locator("#chapter-1 .chapter-en-title")).to_be_visible()
    expect(desktop.locator("#chapter-1 .chapter-zh-title")).to_be_hidden()
    desktop.locator('[data-mode-button="both"]').click()
    expect(desktop.locator("#S044 .en")).to_be_visible()
    expect(desktop.locator("#S044 .zh")).to_be_visible()
    jump(desktop, '#S006 a[href="#R001"]', "R001")
    jump(desktop, '#S012 a[href="#F001"]', "F001")
    for n in range(1, 7):
        zoom(desktop, f'#F{n:03d} [data-zoom]', f"图 {n}")
    jump(desktop, '.interpretation a[href="#EQ-A1"]', "EQ-A1")
    for label in ("A1", "D1"):
        zoom(desktop, f'[data-crop="{label}"]', f"式 ({label})")
    desktop.locator("#S044").evaluate("el => el.scrollIntoView()")
    desktop.screenshot(path=ROOT / "qa" / "reader-appendix-d.png")
    ctx.close()

    ctx = browser.new_context(offline=True, viewport={"width": 390, "height": 844}, is_mobile=True, device_scale_factor=1)
    mobile = ctx.new_page()
    capture_errors(mobile)
    mobile.goto(standalone.as_uri() + "#S005", wait_until="load")
    geometry(mobile, mobile=True)
    mobile.screenshot(path=ROOT / "qa" / "reader-mobile.png")
    mobile.locator("#nav-toggle").click()
    expect(mobile.locator("#navigation")).to_be_visible()
    jump(mobile, '[data-pdf-page="6"]', "S027")
    expect(mobile.locator("#navigation")).to_be_hidden()
    mobile.locator('[data-mode-button="zh"]').click()
    expect(mobile.locator("#S027 .en")).to_be_hidden()
    mobile.locator('[data-mode-button="en"]').click()
    expect(mobile.locator("#S027 .zh")).to_be_hidden()
    mobile.locator('[data-mode-button="both"]').click()
    zoom(mobile, '[data-crop="D1"]', "式 (D1)")
    zoom(mobile, '#F006 [data-zoom]', "图 6")
    mobile.set_viewport_size({"width": 320, "height": 800})
    geometry(mobile, mobile=True)
    assert not errors, errors
    assert not network, network
    ctx.close()
    browser.close()

print("PASS: standalone file with network disabled, 106 bilingual blocks, 6 figures, 2 equation crops, wide and narrow layout, three modes, preserved position, navigation, MathML, dialogs and Escape.")
