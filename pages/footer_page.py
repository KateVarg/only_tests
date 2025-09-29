from pages.base_page import BasePage

class FooterPage(BasePage):
    FOOTER = ".Footer_root___6Q28"
    FOOTER_BUTTON = "footer >> .Footer_button__RHd0Q"
    FOOTER_TELEGRAM = "footer >> .Footer_telegram__Y0DSn"

    def footer_is_visible(self):
        return self.page.locator(self.FOOTER).is_visible()

    def has_footer_button(self):
        return self.page.locator(self.FOOTER_BUTTON).count() > 0

    def has_footer_telegram(self):
        return self.page.locator(self.FOOTER_TELEGRAM).count() > 0
