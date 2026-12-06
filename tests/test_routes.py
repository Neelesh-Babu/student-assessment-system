import unittest
from app import app


class RouteSmokeTests(unittest.TestCase):
    def test_existing_pages_render(self):
        app.config["TESTING"] = True
        with app.test_client() as client:
            for path in ("/", "/general", "/student", "/teacher", "/Question", "/report"):
                with self.subTest(path=path):
                    self.assertEqual(client.get(path).status_code, 200)


if __name__ == "__main__":
    unittest.main()
