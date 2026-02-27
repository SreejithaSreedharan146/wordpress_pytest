import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ThemesPage:

    SEARCH_INPUT = (
        By.CSS_SELECTOR,
        "input.wp-block-search__input[placeholder='Search themes']",
    )
    THEME_TITLES = (
        By.CSS_SELECTOR,
        "h3.theme-name, h2.theme-name, .theme-name, article h2, article h3",
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def search_theme(self, theme_name):
        search_box = self.wait.until(
            EC.presence_of_element_located(self.SEARCH_INPUT)
        )
        search_box.clear()
        search_box.send_keys(theme_name)
        time.sleep(0.3)
        search_box.send_keys(Keys.ENTER)
        try:
            self.wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "article, .theme, [class*='theme-card']")
                )
            )
        except Exception:
            time.sleep(2)

    def get_theme_titles(self):
        selectors = [
            "h3.theme-name",
            "h2.theme-name",
            ".theme-name",
            ".entry-title",
            "article h2",
            "article h3",
            "[class*='theme'] h2",
            "[class*='theme'] h3",
        ]
        for selector in selectors:
            try:
                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                titles = [el.text.strip() for el in elements if el.text.strip()]
                if titles:
                    return titles
            except Exception:
                continue

        try:
            elements = self.driver.find_elements(By.XPATH, "//h2 | //h3")
            return [el.text.strip() for el in elements if el.text.strip()]
        except Exception:
            return []