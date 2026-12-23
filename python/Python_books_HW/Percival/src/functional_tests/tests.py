from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os

MAX_WAIT = 5

class NewVisitorTest(StaticLiveServerTestCase):
    
    def setUp(self):
        self.browser = webdriver.Chrome()
        if test_server := os.environ.get('TEST_SERVER'):
            self.live_server_url = 'http://' + test_server

    def tearDown(self):
        self.browser.close()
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
        self.wait_for_row_in_list_table('2: Cook dinner')
        self.wait_for_row_in_list_table('1: Clean the room')

        # Satisfied user goes to sleep
    
    def test_multiple_users_can_start_lists_at_different_urls(self):
        # User starts a new to-do list
        self.browser.get(self.live_server_url)
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys('Clean the room')
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table('1: Clean the room')

        # He sees that his list has a unique url
        user_list_url = self.browser.current_url
        self.assertRegex(user_list_url, '/lists/.+')

        # Now a new user comes along to the site
        ## We delete all cookies to simulate new user session
        self.browser.delete_all_cookies()

        # He vists the home page. There is no sign of other users lists
        self.browser.get(self.live_server_url)
        page_text = self.browser.find_element(By.TAG_NAME, 'body').text
        self.assertNotIn('Clean the room', page_text)

        # He starts a new list by entering a new item
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys('Buy milk')
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table('1: Buy milk')

        # He gets his own unique url
        user2_list_url = self.browser.current_url
        self.assertRegex(user2_list_url, '/lists/.+')
        self.assertNotEqual(user2_list_url, user_list_url)

        # Again there is no trace of other users lists
        page_text = self.browser.find_element(By.TAG_NAME, 'body').text
        self.assertNotIn('Clean the room', page_text)
        self.assertIn('Buy milk', page_text)

        # Satisfied, they both go to sleep
    
    def test_layout_and_stylign(self):
        # User goes to the home page
        self.browser.get(self.live_server_url)

        # His browser window is set to a very specific size
        self.browser.set_window_size(1024, 768)

        # He notices the input box is nicely centered
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        self.assertAlmostEqual(inputbox.location['x'] + inputbox.size['width'] / 2, 512, delta=10)

        # He starts a new list and notices that the input is nicely centered there too
        inputbox.send_keys('testing')
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table('1: testing')
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        self.assertAlmostEqual(inputbox.location['x'] + inputbox.size['width'] / 2, 512, delta=10)