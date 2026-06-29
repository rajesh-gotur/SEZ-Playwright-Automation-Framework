import os
import json
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def project_root():
    """Dynamically calculates the project root directory once per session."""
    tests_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(tests_dir)


@pytest.fixture(scope="session")
def data_config(project_root):
    """Loads settings from root config safely and initializes target runtime folders."""
    # Ensure screenshots folder exists at root level
    screenshots_dir = os.path.join(project_root, "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    # Load config file configuration profiles
    config_path = os.path.join(project_root, "config", "config.json")
    with open(config_path, "r") as f:
        return json.load(f)


@pytest.fixture(scope="function")
def page(data_config):
    """Initializes Playwright browser session contexts with permanent maximized settings."""
    is_headless = data_config.get("headless", False)

    with sync_playwright() as p:
        # Launch browser with the system maximize argument
        browser = p.chromium.launch(
            headless=is_headless,
            args=["--start-maximized", "--no-sandbox"] if not is_headless else [],
        )

        # FIX: "no_viewport=True" locks the browser window fully open on Windows
        context = browser.new_context(
            accept_downloads=True,
            no_viewport=True if not is_headless else False,
            viewport={"width": 1920, "height": 1080} if is_headless else None,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)...",
            bypass_csp=True,
        )

        # Global asynchronous dialog handling hook inside conftest.py
        def auto_accept_alerts(dialog):
            print(
                f"\n[Global Handler] Intercepted active browser modal: {dialog.message}"
            )
            dialog.accept()

        # Bind global event listener configuration to context pages
        context.on("dialog", auto_accept_alerts)

        page = context.new_page()
        page.goto(data_config["url"])

        yield page

        print(
            "\n[Teardown Engine] Killing Playwright automation session context cleanly."
        )
        context.close()
        browser.close()
