import unittest
from selenium import webdriver

class NewVisitorTest(unittest.TestCase):
    
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        self.browser.quit()

    def test_can_start_a_todo_list(self):
        # User heard about new to-do app.
        # He goes to check its homepage out
        self.browser.get("http://localhost:8000")

        # He notices to-do in the page title
        self.assertIn('To-Do', self.browser.title)

        # He is invited to add a new task
        self.fail('Finish the test')
        # He adds new task 'Clean the room' into a text box

        # When he hits enter, the page updates, and now the page lists
        # "1: Clean the room" as an item of to-do list

        # Satisfied, he goes to sleep

unittest.main()