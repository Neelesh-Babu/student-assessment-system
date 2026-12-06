import unittest
from app import app


class RouteSmokeTests(unittest.TestCase):
    def test_existing_pages_render(self):
        app.config["TESTING"] = True
        with app.test_client() as client:
            for path in ("/", "/general", "/student", "/teacher", "/Question", "/report"):
                with self.subTest(path=path):
                    self.assertEqual(client.get(path).status_code, 200)

    def test_missing_route_returns_404(self):
        with app.test_client() as client:
            self.assertEqual(client.get('/not-a-route').status_code, 404)

    def test_local_stylesheets_are_served(self):
        with app.test_client() as client:
            for filename in ('questions.css', 'student.css', 'style.css'):
                with self.subTest(filename=filename):
                    response = client.get('/static/' + filename)
                    self.assertEqual(response.status_code, 200)
                    self.assertIn('text/css', response.content_type)
                    response.close()


if __name__ == "__main__":
    unittest.main()
