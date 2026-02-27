import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    EXTEND_NAV_LABEL = (
        By.XPATH,
        "//span[@class='wp-block-navigation-item__label' and text()='Extend']",
    )
    THEMES_LINK = (
        By.XPATH,
        "//span[@class='wp-block-navigation-item__label' and text()='Themes']",
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_title(self):
        return self.driver.title

    def hover_extend_menu(self):
        extend_el = self.wait.until(
            EC.presence_of_element_located(self.EXTEND_NAV_LABEL)
        )
        ActionChains(self.driver).move_to_element(extend_el).perform()
        time.sleep(1)

    def click_themes(self):
        try:
            themes_el = self.wait.until(
                EC.element_to_be_clickable(self.THEMES_LINK)
            )
            themes_el.click()
        except Exception:
            try:
                themes_el = self.driver.find_element(
                    By.XPATH,
                    "//a[contains(@href,'themes') and .//*[text()='Themes']]"
                )
                self.driver.execute_script("arguments[0].click();", themes_el)
            except Exception:
                self.driver.get("https://wordpress.org/themes/")

        self.wait.until(EC.url_contains("themes"))