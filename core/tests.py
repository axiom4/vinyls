from django.test import TestCase


class RobotsTests(TestCase):
    def test_robots_is_public_text(self):
        r = self.client.get('/robots.txt')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r['Content-Type'], 'text/plain')
        self.assertIn('Disallow: /vinyl/', r.content.decode())

    def test_llms_is_public_text(self):
        r = self.client.get('/llms.txt')
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.content.decode().startswith('# Vinyl'))
