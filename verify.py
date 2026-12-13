import os
import subprocess
import time
import urllib.request
from playwright.sync_api import sync_playwright

# === EDITABLE SETTINGS ===
NPM = ["cmd", "/c", "npm"] if os.name == "nt" else ["npm"]
DEV_CMD = NPM + ["run", "dev"]
APP_URL = "http://localhost:5173"
WAIT_SECONDS = 30
# =========================

def wait_for_server(url, timeout):
    start = time.time()
    while time.time() - start < timeout:
        try:
            urllib.request.urlopen(url, timeout=1)
            return True
        except Exception:
            time.sleep(0.5)
    return False

def run_verification():
    # 1. Run build/lint check first (catches TypeScript/syntax errors fast)
    build = subprocess.run(NPM + ["run", "build"], capture_output=True, text=True)
    if build.returncode != 0:
        print("BUILD_FAILED:")
        print(build.stderr[-1000:] or build.stdout[-1000:])
        return

    # 2. Start dev server in background
    server = subprocess.Popen(DEV_CMD, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    errors = []

    try:
        if not wait_for_server(APP_URL, WAIT_SECONDS):
            print(f"SERVER_TIMEOUT: {APP_URL} did not start within {WAIT_SECONDS}s")
            return

        # 3. Open Headless Chromium and capture console/runtime errors
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.on("pageerror", lambda err: errors.append(f"PAGE_ERROR: {err}"))
            page.on("console", lambda msg: errors.append(f"CONSOLE_ERROR: {msg.text}") if msg.type == "error" else None)

            response = page.goto(APP_URL, wait_until="load")
            page.wait_for_timeout(2000)
            if response and response.status >= 400:
                errors.append(f"HTTP_ERROR: Status {response.status}")

            title = page.title()
            browser.close()

        # 4. Print short, token-saving summary
        if errors:
            print("UI_CHECK_FAILED:")
            for e in errors[:10]:
                print(f"- {e}")
        else:
            print(f"SUCCESS: Build passed, '{title}' loaded cleanly on {APP_URL} with 0 console errors.")

    finally:
        # Always shut down the dev server cleanly
        server.terminate()
        server.wait()

if __name__ == "__main__":
    run_verification()
