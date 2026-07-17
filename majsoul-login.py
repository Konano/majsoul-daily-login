import sys
from datetime import datetime
from pathlib import Path
from time import sleep

from playwright.sync_api import sync_playwright

if len(sys.argv) != 3:
    raise SystemExit(f"Usage: {Path(sys.argv[0]).name} <email> <password>")

email, passwd = sys.argv[1:]

screenshot_dir = Path("screenshots")
screenshot_dir.mkdir(parents=True, exist_ok=True)
run_timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")


def take_screenshot(page, step):
    screenshot_path = screenshot_dir / f"{run_timestamp}-{step}.png"
    page.screenshot(path=str(screenshot_path), full_page=True)
    print(f"Screenshot saved: {screenshot_path}")


with sync_playwright() as p:
    # 1. open browser
    browser = p.chromium.launch(
        headless=True,
        args=[
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-blink-features=AutomationControlled",
        ],
    )
    context = browser.new_context(viewport={"width": 1280, "height": 800})
    page = context.new_page()

    try:
        page.goto("https://game.maj-soul.net/1/")
        print("Loading game...")
        page.wait_for_selector("canvas", timeout=60000)
        print("Canvas loaded, waiting for game to be ready...")
        sleep(90)
        print("Game loaded.")
        take_screenshot(page, "01-game-loaded")

        # Get canvas bounding box to calculate offsets relative to center
        canvas = page.query_selector("canvas")
        assert canvas is not None, "Canvas element not found"
        box = canvas.bounding_box()
        assert box is not None, "Canvas bounding box not found"
        center_x = box["x"] + box["width"] / 2
        center_y = box["y"] + box["height"] / 2

        # 2. input email (offset from center: +350, -135)
        page.mouse.click(center_x + 350, center_y - 135)
        sleep(1)
        page.keyboard.type(email)
        sleep(1)
        take_screenshot(page, "02-email-entered")

        # 3. input password (offset from center: +350, -50)
        page.mouse.click(center_x + 350, center_y - 50)
        sleep(1)
        page.keyboard.type(passwd)
        sleep(1)
        take_screenshot(page, "03-password-entered")

        # 4. login (offset from center: +350, +60)
        page.mouse.click(center_x + 350, center_y + 60)
        take_screenshot(page, "04-login-submitted")
        print("Entering game...")
        sleep(60)  # loading...
        take_screenshot(page, "05-login-completed")
        print("Login completed")
    except Exception:
        try:
            take_screenshot(page, "error")
        except Exception as screenshot_error:
            print(f"Failed to save error screenshot: {screenshot_error}")
        raise
    finally:
        browser.close()
