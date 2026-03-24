import pytest
import yaml
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from base.base_page import BasePage
import time
import os

# 读取yaml文件中的那六组数据
def get_test_data():
    current_path = os.path.abspath(__file__)
    project_root = os.path.dirname(os.path.dirname(current_path))
    yaml_path = os.path.join(project_root, "data", "login_data.yaml")
    with open(yaml_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

class TestLogin:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.login_page=BasePage(self.driver)

    def teardown_method(self):
        self.driver.quit()

    @pytest.mark.parametrize("item", get_test_data())
    def test_login(self, item):
        self.login_page.open_url("https://www.saucedemo.com")
        time.sleep(2)
        self.login_page.input_text((By.ID, "user-name"), item["username"])
        self.login_page.input_text((By.ID, "password"), item["password"])
        self.login_page.click_element((By.ID, "login-button"))
        if "inventory" in item["expected"]:
            assert "inventory" in self.driver.current_url
        else:
            error_msg = self.login_page.get_text((By.CSS_SELECTOR, "h3[data-test='error']"))
            assert item["expected"] in error_msg
