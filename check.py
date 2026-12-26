"""Open every game on a phone-sized screen, tap it, and report errors."""
import pathlib
import shutil
import sys

from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parent.parent
shots = root / "screenshots"
shots.mkdir(exist_ok=True)
games = sorted(root.glob("games/*/index.html"))
failed = not games

with sync_playwright() as p:
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    browser = p.chromium.launch(executable_path=chrome)
    for game in games:
        name = game.parent.name
        page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: m.type == "error" and errors.append(m.text))
        page.on("request", lambda r: r.url.startswith("http") and errors.append("external request: " + r.url))
        page.goto(game.as_uri())
        page.wait_for_timeout(500)
        before = page.screenshot(path=str(shots / f"{name}-start.png"))
        page.touchscreen.tap(195, 422)
        page.wait_for_timeout(1500)
        after = page.screenshot(path=str(shots / f"{name}-play.png"))
        if before == after:
            errors.append("screen did not change after a tap")
        print(("FAIL" if errors else "PASS"), name, *errors, sep="  ")
        failed = failed or bool(errors)
        page.close()
    browser.close()

sys.exit(1 if failed else 0)
