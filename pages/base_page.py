from playwright.sync_api import Page, TimeoutError

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")
        self.wait_if_blocked()

    def fill(self, selector: str, value: str):
        self.wait_if_blocked()
        self.page.wait_for_selector(selector, timeout=60000)
        self.page.fill(selector, value)
        self.page.press(selector, "Enter")
        self.wait_if_blocked()

    def click(self, selector: str):
        self.wait_if_blocked()
        self.page.wait_for_selector(selector, timeout=60000)
        self.page.click(selector)
        self.wait_if_blocked()

    def wait_if_blocked(self, max_wait: int = 300):
        blockers = [
            "text=I’m not a robot",
            "text=I'm not a robot",
            "text=Accept all",
            "text=Accept cookies",
            "text=Before you continue",
            "iframe[src*='captcha']",
            "iframe[src*='recaptcha']",
        ]

        for _ in range(max_wait):
            for selector in blockers:
                try:
                    if self.page.locator(selector).first.is_visible(timeout=500):
                        print("⏸ BLOCKING SCREEN DETECTED — waiting for human action...")
                        self.page.wait_for_timeout(1000)
                        break
                except TimeoutError:
                    pass
            else:
                return

        print("⚠️ Manual wait timeout reached. Continuing...")

    def screenshot(self, name: str):
        self.wait_if_blocked()
        self.page.wait_for_load_state("networkidle")
        self.page.screenshot(path=name)
