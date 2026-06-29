from utils.ocr_engine import OCREngine
from pages.login_page import SEZLoginPage


def test_login(page, data_config):
    """Verifies end-to-end SEZ authentication and automated report export workflows via Playwright."""
    ocr = OCREngine()
    login_page = SEZLoginPage(page)

    print("\n[Executing] Initializing Playwright login pipeline workflow...")

    # The clean, readable Fluent Automation Chain using Playwright
    login_page.execute_login(
        data_config["username"], data_config["password"], ocr
    ).navigate_to_export_excel(
        data_config["from_date"], data_config["to_date"], data_config["pdf_path"]
    )

    print("[Success] Playwright pipeline execution finalized.")
