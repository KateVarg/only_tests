import pytest
from pages.footer_page import FooterPage

PAGES = [
    "https://only.digital/",
    "https://only.digital/projects",
    "https://only.digital/fields"
]

@pytest.mark.parametrize("url", PAGES)
def test_footer_elements(page, url):
    footer = FooterPage(page)
    footer.open(url)

    assert footer.footer_is_visible(), f"Футер не найден на {url}"
    assert footer.has_footer_button(), f"Нет кнопки Начать проект в футере {url}"
    assert footer.has_footer_telegram(), f"Нет блока с контактом Telegram в футере {url}"
