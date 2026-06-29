from utils.ocr_engine import OCREngine
from pages.login_page import SEZLoginPage
from utils.logger import get_logger

logger = get_logger()


def test_print_boe(page, data_config):
    """Verifies end-to-end SEZ authentication and target BOE PDF printing flows via Playwright."""
    logger.info("Playwright BOE Test Started")

    ocr = OCREngine()
    login_page = SEZLoginPage(page)

    # The clean, readable Fluent Automation Chain handling tabs and iframes seamlessly
    login_page.execute_login(
        data_config["username"], data_config["password"], ocr
    ).navigate_to_print(data_config["request_id"], data_config["pdf_path"])

    logger.info("Playwright BOE Test Completed Successfully")
