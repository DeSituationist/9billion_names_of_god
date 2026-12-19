from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

MAX_WAIT = 5

class NewVisitorTest(LiveServerTestCase):
    
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        self.browser.quit()

    def wait_for_row_in_list_table(self, row_text):
        start_time = time.time()
        while True:
            try: 
                table = self.browser.find_element(By.ID, 'id_list_table')
                rows = table.find_elements(By.TAG_NAME, 'tr')
                self.assertIn(row_text, [row.text for row in rows])
                return
            except (AssertionError, WebDriverException):
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)

    def test_can_start_a_todo_list(self):
        # User heard about new to-do app.
        # He goes to check its homepage out
        self.browser.get(self.live_server_url)

        # He notices to-do in the page title and header
        self.assertIn('To-Do', self.browser.title)
        header_text = self.browser.find_element(By.TAG_NAME, 'h1').text
        self.assertIn('To-Do', header_text)

        # He is invited to add a new task
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        self.assertEqual(inputbox.get_attribute('placeholder'), 'Enter a to-do item')

        # He adds new task 'Clean the room' into a text box
        inputbox.send_keys('Clean the room')

        # When he hits enter, the page updates, and now the page lists
        # "1: Clean the room" as an item of to-do list
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table('1: Clean the room')

        # There is still a text box invitting him to add another item.
        # He enters 'Cook dinner'
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys('Cook dinner')
        inputbox.send_keys(Keys.ENTER)

        # The page updates again, and show both item on user's list
        self.wait_for_row_in_list_table('1: Clean the room')
        self.wait_for_row_in_list_table('2: Cook dinner')

        # Satisfied user goes to sleep