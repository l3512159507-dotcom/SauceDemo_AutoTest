from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        # 初始化的时候，把浏览器的方向盘driver交接给这个类
        self.driver = driver
    def open_url(self,url):
        """打开指定的网页"""
        self.driver.get(url)
    def find_element(self,locator,timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
    def input_text(self,locator,text):
        """在一个输入框里输入文字"""
        element = self.find_element(locator) #先找到那个输入框
        element.clear() #把里面的旧内容全部删了，防止干扰
        element.send_keys(text) #像键盘敲字那样把text输入进去
    def click_element(self,locator):
        """点击某个按钮"""
        element = self.find_element(locator) #先找到那个按钮
        element.click() #点击
    def get_text(self,locator):
        """"获取网页上某段文字内容，用来验证报错信息对不对"""

        return self.find_element(locator).text