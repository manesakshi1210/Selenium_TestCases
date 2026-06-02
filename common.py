from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest


class Common:

    EMAIL_TEXTBOX = (
        By.XPATH,
        "/html/body/div[2]/div[2]/div/div[2]/div/div/div[2]/div[1]/input"
    )

    PASSWORD_TEXTBOX = (
        By.XPATH,
        "/html/body/div[2]/div[2]/div/div[2]/div/div/div[2]/div[2]/input"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "/html/body/div[2]/div[2]/div/div[2]/div/div/div[2]/button"
    )

    @classmethod
    def load_config(cls):

        config = {}

        with open("config.txt", "r") as file:

            for line in file:

                line = line.strip()

                if line.startswith("#") or "=" not in line:
                    continue

                key, value = line.split("=", 1)

                config[key.strip()] = value.strip()

        cls.username_value = config["username"]
        cls.password_value = config["password"]
        cls.app_path = config["app_path"]
        cls.dashboard_path = config["dashboard_path"]

    @pytest.fixture(autouse=True)
    def setup(self):

        self.load_config()

        self.driver = webdriver.Chrome()

        self.driver.maximize_window()

        self.driver.implicitly_wait(10)

        yield

        self.driver.quit()