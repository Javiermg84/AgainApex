import pytest
from allure_commons import fixture
from selenium import webdriver

@pytest.fixture()
def setup():
    driver = webdriver.Chrome()
    #driver = webdriver.firefox()
    #driver = webdriver.safari()
    return driver