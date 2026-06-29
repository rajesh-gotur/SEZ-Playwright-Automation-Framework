import os
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger()


class SEZDashboardPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        # ---------------- Welcome Tour ----------------
        self.driver_popup = page.locator(".driver-popover")
        self.driver_overlay = page.locator(".driver-overlay")
        self.driver_close = page.locator(".driver-popover-close-btn")

        # ---------------- Dashboard ----------------
        self.reports_link = page.get_by_role("link", name="Reports", exact=True)
        self.trade_data_link = "#ctl00_DefaultContent_hpTradeData"

        self.module_dropdown = page.locator("#ctl00_DefaultContent_ddlModuleName")

        self.from_date_input = page.locator(
            "#ctl00_DefaultContent_dtFromDt_txtMaskedDate"
        )

        self.to_date_input = page.locator(
            "#ctl00_DefaultContent_dtToDate_txtMaskedDate"
        )

        self.export_button = page.get_by_role(
            "button",
            name="EXPORT TO EXCEL",
        )

        # ---------------- Search Request ----------------

        self.search_request_button = page.get_by_role(
            "link",
            name="Search Request",
        )

        self.clear_from_date = page.locator(
            "#ctl00_DefaultContent_DatePicker_RequestFromDate_txtMaskedDate"
        )

        self.clear_to_date = page.locator(
            "#ctl00_DefaultContent_DatePicker_RequestToDate_txtMaskedDate"
        )

        self.request_id_textfield = page.locator("#ctl00_DefaultContent_txtRequestID")

        self.search_button = page.get_by_role(
            "button",
            name="Search",
        )

        # ---------------- Print ----------------

        self.logout_button = page.locator("#ctl00_LoginStatus")

        self.view_receipt = page.get_by_role("button", name="View/ Print")

        self.req_id_link_template = "xpath=//a[text()='{}']"

        self.print_iframe_selector = "#dialog-body"

        self.original_checkbox = "#cbNo_0"

        self.ok_button = "xpath=//input[@value='OK']"

    # -------------------------------------------------

    def handle_welcome_popup(self):

        logger.info("Checking Welcome Tour...")

        self.page.wait_for_timeout(1000)

        try:
            if self.driver_popup.is_visible():
                logger.info("Welcome Tour detected.")

                self.driver_close.evaluate("(el)=>el.click()")

                self.driver_popup.wait_for(
                    state="hidden",
                    timeout=5000,
                )

                logger.info("Welcome Tour closed.")

        except Exception as e:
            logger.warning(f"Unable to close Welcome Tour : {e}")

    # -------------------------------------------------

    def navigate_to_export_excel(self, from_date, to_date, download_path):

        logger.info("Dashboard Loaded")

        self.wait_page_ready()

        self.handle_welcome_popup()

        logger.info("Opening Reports...")

        self.click(self.reports_link)

        self.click(self.trade_data_link)

        logger.info("Selecting BILL OF ENTRY")

        self.select_dropdown(self.module_dropdown, "17")

        self.enter_date(self.from_date_input, from_date)

        self.enter_date(self.to_date_input, to_date)

        with self.page.expect_download(timeout=30000) as download_info:
            self.click(self.export_button)

        download = download_info.value

        file_path = os.path.join(download_path, download.suggested_filename)

        download.save_as(file_path)

        logger.info(f"Downloaded : {file_path}")

        self.page.wait_for_timeout(1000)

        logger.info("Selecting DTA SALE")

        self.select_dropdown(self.module_dropdown, "26")

        with self.page.expect_download(timeout=30000) as download_info:
            self.click(self.export_button)

        download = download_info.value

        file_path = os.path.join(download_path, download.suggested_filename)

        download.save_as(file_path)

        logger.info(f"Downloaded : {file_path}")

        self.click(self.logout_button)

        logger.info("Logged Out Successfully")

        return self

    # -------------------------------------------------

    def navigate_to_print(self, req_id, pdf_path):

        logger.info("Dashboard Loaded")

        self.wait_page_ready()

        self.handle_welcome_popup()

        self.click(self.search_request_button)

        self.enter_date(self.clear_from_date, "")

        self.enter_date(self.clear_to_date, "")

        self.type(self.request_id_textfield, req_id)

        self.click(self.search_button)

        self.click(self.req_id_link_template.format(req_id))

        self.click(self.view_receipt)

        context = self.page.context

        frame = self.page.frame_locator(self.print_iframe_selector)

        frame.locator(self.original_checkbox).evaluate("(el)=>el.click()")

        with context.expect_page() as page_info:
            frame.locator(self.ok_button).evaluate("(el)=>el.click()")

        new_page = page_info.value

        new_page.wait_for_load_state("networkidle")

        pdf_file = os.path.join(pdf_path, f"{req_id}.pdf")

        self.save_page_as_pdf(pdf_file, new_page)

        self.verify_file_exists(pdf_file)

        new_page.close()

        self.click(self.logout_button)

        logger.info("Logged Out Successfully")

        return self
