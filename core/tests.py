from django.test import TestCase


class RobotsTests(TestCase):
    def test_robots_is_public_text(self):
        r = self.client.get('/robots.txt')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r['Content-Type'], 'text/plain')
        self.assertIn('Disallow: /vinyl/', r.content.decode())
