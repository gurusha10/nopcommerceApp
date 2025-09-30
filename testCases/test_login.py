from selenium import webdriver
from pageObjects.LoginPage import LoginPage
import pytest
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen

class Test_001_login:
    baseURL = ReadConfig.getApplicationURl()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    logger=LogGen.loggen()

    def test_homePageTitle(self,setup):

        self.logger.info("********Test_001_login started**********")
        self.logger.info("********Verifying login page title**********")

        self.driver = setup
        self.driver.get(self.baseURL)
        act_title= self.driver.title

        if act_title == "nopCommerce demo store. Login":
            assert True
            self.logger.info("********Homepage title verified**********")

            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_homePageTitle.png")
            self.logger.error("********Homepage title not verified**********")
            self.driver.close()
            assert False

    def test_login(self,setup):
        self.logger.info("********Login test started**********")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.lg = LoginPage(self.driver)
        self.lg.setUsername(self.username)
        self.lg.setPassword(self.password)
        self.lg.clickLogin()
        act_title= self.driver.title

        if act_title == "Dashboard / nopCommerce administration":
            assert True
            self.driver.close()
            self.logger.info("********Login verified**********")

        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_login.png")
            self.driver.close()
            self.logger.error("********Login failed to verify**********")
            assert False
