import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from common import Common


class TestLogin(Common):

    def test_01_page_load(self):

        self.driver.get(self.app_path)

        assert "yesitrains" in self.driver.current_url.lower()

    def test_02_email_field_visible(self):

        self.driver.get(self.app_path)

        email = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.EMAIL_TEXTBOX
            )
        )

        assert email.is_displayed()

    def test_03_password_field_visible(self):

        self.driver.get(self.app_path)

        password = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.PASSWORD_TEXTBOX
            )
        )

        assert password.is_displayed()

    def test_04_login_button_visible(self):

        self.driver.get(self.app_path)

        button = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.LOGIN_BUTTON
            )
        )

        assert button.is_displayed()

    def test_05_valid_login(self):

        self.driver.get(self.app_path)

        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.EMAIL_TEXTBOX
            )
        )

        self.driver.find_element(
            *self.EMAIL_TEXTBOX
        ).send_keys(
            self.username_value
        )

        self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        ).send_keys(
            self.password_value
        )

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        time.sleep(5)

        assert self.driver.current_url != self.app_path

    def test_06_invalid_login(self):

        self.driver.get(self.app_path)

        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.EMAIL_TEXTBOX
            )
        )

        self.driver.find_element(
            *self.EMAIL_TEXTBOX
        ).send_keys(
            "invalid@gmail.com"
        )

        self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        ).send_keys(
            "wrongpassword123"
        )

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        time.sleep(5)

        assert self.driver.current_url == self.app_path

    def test_07_blank_email_and_password(self):

        self.driver.get(self.app_path)

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        time.sleep(2)

        assert self.driver.current_url == self.app_path

    def test_08_blank_email(self):

        self.driver.get(self.app_path)

        self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        ).send_keys(
            self.password_value
        )

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        time.sleep(2)

        assert self.driver.current_url == self.app_path

    def test_09_blank_password(self):

        self.driver.get(self.app_path)

        self.driver.find_element(
            *self.EMAIL_TEXTBOX
        ).send_keys(
            self.username_value
        )

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        time.sleep(2)

        assert self.driver.current_url == self.app_path

    def test_10_invalid_email_format(self):

        self.driver.get(self.app_path)

        self.driver.find_element(
            *self.EMAIL_TEXTBOX
        ).send_keys(
            "abc"
        )

        self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        ).send_keys(
            self.password_value
        )

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        time.sleep(2)

        assert self.driver.current_url == self.app_path

    def test_11_password_field_accepts_input(self):

        self.driver.get(self.app_path)

        password = self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        )

        password.send_keys(
            "Test123@"
        )

        assert password.get_attribute(
            "value"
        ) == "Test123@"

    def test_12_email_field_accepts_input(self):

        self.driver.get(self.app_path)

        email = self.driver.find_element(
            *self.EMAIL_TEXTBOX
        )

        email.send_keys(
            "test@gmail.com"
        )

        assert email.get_attribute(
            "value"
        ) == "test@gmail.com"

    def test_13_password_masked(self):

        self.driver.get(self.app_path)

        password = self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        )

        assert password.get_attribute(
            "type"
        ) == "password"

    def test_14_email_max_length(self):

        self.driver.get(self.app_path)

        email = self.driver.find_element(
            *self.EMAIL_TEXTBOX
        )

        email.send_keys(
            "a" * 60
        )

        assert len(
            email.get_attribute(
                "value"
            )
        ) <= 60

    def test_15_password_max_length(self):

        self.driver.get(self.app_path)

        password = self.driver.find_element(
            *self.PASSWORD_TEXTBOX
        )

        maxlength = password.get_attribute(
            "maxlength"
          )

        print("Max Length:", maxlength) 
        
        assert maxlength == "15"

    def test_16_login_button_clickable(self):

        self.driver.get(self.app_path)

        button = WebDriverWait(
            self.driver,
            20
        ).until(
            EC.element_to_be_clickable(
                self.LOGIN_BUTTON
            )
        )

        assert button.is_enabled()