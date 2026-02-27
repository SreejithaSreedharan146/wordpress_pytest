import pytest
from pages.home_page import HomePage
from pages.themes_page import ThemesPage

pytestmark = pytest.mark.scenario2


class TestWordPressScenario2:

    def test_wordpress_scenario2(self, driver):

        home = HomePage(driver)
        title = home.get_title()
        print("\n[Step 1] Page title: " + title)
        assert "WordPress" in title, "Title mismatch! Got: " + title
        print("[Step 1] PASSED - Title verified")

        home.hover_extend_menu()
        home.click_themes()
        current_url = driver.current_url
        print("[Step 2] Navigated to: " + current_url)
        assert "themes" in current_url.lower(), "URL mismatch! Got: " + current_url
        print("[Step 2] PASSED - Themes page loaded")

        themes = ThemesPage(driver)
        theme_name = "Astra"
        print("[Step 3] Searching for theme: " + theme_name)
        themes.search_theme(theme_name)

        titles = themes.get_theme_titles()
        print("[Step 3] Themes found for search '" + theme_name + "': " + str(len(titles)))

        assert len(titles) > 0, "No theme titles displayed after searching: " + theme_name
        print("[Step 3] PASSED - Themes are displayed for: " + theme_name)

        print("\nAll steps completed successfully in one browser session!")