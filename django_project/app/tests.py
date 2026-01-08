from django.test import TestCase
from django.urls import reverse


class ViewTests(TestCase):
    def test_home_page_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_quotes_page_status_code(self):
        response = self.client.get('/quotes/')
        self.assertEqual(response.status_code, 200)

    def test_home_page_template(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'home.html')

    def test_quotes_page_template(self):
        response = self.client.get('/quotes/')
        self.assertTemplateUsed(response, 'quotes_list.html')