from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import unittest

class NewVisitorTest(unittest.TestCase):
    
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        self.browser.quit()

    def test_can_start_a_todo_list(self):
        # User heard about new to-do app.
        # He goes to check its homepage out
        self.browser.get("http://localhost:8000")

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
        time.sleep(1)

        table = self.browser.find_element(By.ID, 'id_list_table')
        rows = table.find_elements(By.TAG_NAME, 'tr')
        self.assertTrue(any(row.text == '1: Clean the room' for row in rows), 'New to-do item did not appear in the table')

        # There is still a text box invitting him to add another item.
        # He enters 'Cook dinner'
        self.fail('Finish the test!')

        # The page updates again, and show both item on user's list
unittest.main()