import os
from pages.base_page import BasePage
from pages.dashboard_page import SEZDashboardPage
from utils.logger import get_logger

logger = get_logger()


class SEZLoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        # Login Page Locators
        self.username_input = page.get_by_role("textbox", name="User Name")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.captcha_input = page.get_by_role("textbox", name="Captcha")
        self.login_button = page.get_by_role("button", name="Login")

        # CAPTCHA Image
        self.captcha_image = page.locator("#captchaControlRevamp_imgCaptcha")

    def execute_login(self, user: str, password: str, ocr_engine):
        """
        Performs complete login and returns Dashboard Page object.
        """

        logger.info("========== SEZ Login Started ==========")

        # Wait until login page is fully loaded
        self.wait_page_ready()

        logger.info("Entering Username...")
        self.type(self.username_input, user)

        logger.info("Entering Password...")
        self.type(self.password_input, password)

        # Capture CAPTCHA
        raw_path = os.path.join("screenshots", "raw.png")

        logger.info("Capturing CAPTCHA image...")
        self.capture_element(self.captcha_image, raw_path)

        # OCR
        captcha_text = ocr_engine.resolve_captcha(raw_path)

        logger.info(f"OCR Result : {captcha_text}")

        if not captcha_text:
            raise Exception("OCR failed. CAPTCHA text is empty.")

        logger.info("Entering CAPTCHA...")
        self.type(self.captcha_input, captcha_text)

        logger.info("Clicking Login button...")
        self.click(self.login_button)

        # Wait for dashboard navigation
        self.page.wait_for_load_state("domcontentloaded")

        logger.info("Login Successful.")

        return SEZDashboardPage(self.page)
