import os
from playwright.sync_api import Page, Locator, TimeoutError
from utils.logger import get_logger

logger = get_logger()


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # ------------------------------------------------------------------
    # Locator Helper
    # ------------------------------------------------------------------

    def _get_locator(self, selector_or_locator) -> Locator:
        if isinstance(selector_or_locator, Locator):
            return selector_or_locator
        return self.page.locator(selector_or_locator)

    # ------------------------------------------------------------------
    # Wait Helpers
    # ------------------------------------------------------------------

    def wait_page_ready(self, timeout=30000):
        """Wait until page is fully loaded."""
        self.page.wait_for_load_state("domcontentloaded", timeout=timeout)
        self.page.wait_for_load_state("networkidle", timeout=timeout)

    def wait_visible(self, selector_or_locator, timeout=10000):
        locator = self._get_locator(selector_or_locator)
        locator.wait_for(state="visible", timeout=timeout)
        return locator

    def wait_hidden(self, selector_or_locator, timeout=10000):
        locator = self._get_locator(selector_or_locator)
        locator.wait_for(state="hidden", timeout=timeout)

    def is_visible(self, selector_or_locator):
        try:
            return self._get_locator(selector_or_locator).is_visible()
        except Exception:
            return False

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def click(self, selector_or_locator, timeout=10000):
        locator = self.wait_visible(selector_or_locator, timeout)

        try:
            locator.click(timeout=timeout)

        except Exception as e:
            logger.warning(f"Normal click failed : {e}")
            logger.info("Trying JavaScript click...")

            locator.evaluate("(el) => el.click()")

    def type(self, selector_or_locator, text: str, timeout=10000):
        locator = self.wait_visible(selector_or_locator, timeout)

        try:
            locator.fill(text)

        except Exception as e:
            logger.warning(f"Normal fill failed : {e}")
            logger.info("Trying JavaScript input...")

            locator.evaluate(
                """
                (el,value)=>{
                    el.focus();
                    el.value="";
                    el.value=value;

                    el.dispatchEvent(new Event("input",{bubbles:true}));
                    el.dispatchEvent(new Event("change",{bubbles:true}));

                    el.blur();
                }
                """,
                text,
            )

    def select_dropdown(
        self,
        selector_or_locator,
        option,
        by="value",
        timeout=10000,
    ):
        """
        Select option from HTML dropdown.

        by =
            value
            label
            index
        """

        locator = self.wait_visible(selector_or_locator, timeout)

        try:
            if by.lower() == "value":
                locator.select_option(value=str(option))

            elif by.lower() == "label":
                locator.select_option(label=str(option))

            elif by.lower() == "index":
                locator.select_option(index=int(option))

            else:
                raise ValueError(f"Unsupported dropdown selection type : {by}")

            logger.info(f"Dropdown selected successfully [{by}] -> {option}")

        except TimeoutError:
            logger.error(f"Timed out selecting dropdown [{by}] -> {option}")
            raise

        except Exception as e:
            logger.error(f"Failed selecting dropdown [{by}] -> {option}. Error : {e}")
            raise

    def get_dropdown_options(self, selector_or_locator):
        """
        Returns all dropdown options.
        Useful for debugging.
        """

        locator = self.wait_visible(selector_or_locator)

        options = locator.evaluate(
            """
            (el)=>{
                return Array.from(el.options).map(opt=>({
                    value:opt.value,
                    label:opt.text.trim()
                }));
            }
            """
        )

        logger.info(f"Dropdown Options : {options}")

        return options

    def enter_date(self, selector_or_locator, value: str):
        locator = self.wait_visible(selector_or_locator)

        locator.evaluate(
            """
            (el,value)=>{
                el.removeAttribute("readonly");

                el.focus();

                el.value="";
                el.value=value;

                el.dispatchEvent(new Event("input",{bubbles:true}));
                el.dispatchEvent(new Event("change",{bubbles:true}));

                el.blur();
            }
            """,
            value,
        )

    def capture_element(self, selector_or_locator, save_path: str):
        locator = self.wait_visible(selector_or_locator)

        locator.screenshot(path=save_path)

        logger.info(f"Screenshot saved : {save_path}")

    def send_keys(self, selector_or_locator, value):
        self.type(selector_or_locator, value)

    def js_click(self, selector_or_locator):
        locator = self.wait_visible(selector_or_locator)

        locator.evaluate("(el)=>el.click()")

    # ------------------------------------------------------------------
    # PDF
    # ------------------------------------------------------------------

    def save_page_as_pdf(self, file_path: str, target_page=None):
        active_page = target_page if target_page else self.page

        active_page.pdf(
            path=file_path,
            print_background=True,
            landscape=False,
        )

        logger.info(f"PDF saved : {file_path}")

    def verify_file_exists(self, file_path: str):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"PDF file was not created : {file_path}")

        logger.info(f"PDF verified : {file_path}")
