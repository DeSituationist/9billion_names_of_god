from django.test import TestCase

# Create your tests here.
class HomePageTest(TestCase):
    '''
    def test_home_page_returns_correct_html(self):
        request = HttpRequest()
        response = home_page(request)
        html = response.content.decode('utf-8')
        self.assertIn("<title>To-Do lists</title>", html)
        self.assertTrue(html.startswith("<html>"))
        self.assertTrue(html.endswith("</html>"))

    def test_home_page_returns_correct_html_2(self):
        response = self.client.get('/')
        self.assertContains(response, "<title>To-Do lists</title>")
    '''
    def test_uses_home_template(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'lists/home.html')

    def test_renders_input_form(self):
        response = self.client.get('/')
        self.assertContains(response, '<form method="POST">')
        self.assertContains(response, '<input name="item_text">')

    def test_can_save_a_POST_request(self):
        response = self.client.post('/', data={'item_text': 'A new list item'})
        self.assertContains(response, 'A new list item')