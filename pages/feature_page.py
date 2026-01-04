from pages.base_page import BasePage

class FeaturePage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    def search(self, text):
        self.fill("textarea[name='q'], input[name='q'], input[type='search']", text)

    def wait_for_results(self):
        self.page.wait_for_load_state('networkidle')

    def click_element(self):
        self.click("a:has-text('Images'), a:has-text('News'), a:has-text('Videos'), a:has-text('Shopping')")
