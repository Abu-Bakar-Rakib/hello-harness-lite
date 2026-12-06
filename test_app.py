import unittest, threading, urllib.request, json, time
from http.server import HTTPServer
from app import Handler

class TestApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 8001), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        time.sleep(0.5)
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:8001{path}") as r:
            return json.loads(r.read())
    def test_home(self):
        self.assertEqual(self.get("/")["status"], "ok")
    def test_health(self):
        self.assertEqual(self.get("/health")["status"], "healthy")
    def test_hello(self):
        self.assertIn("Rakib", self.get("/hello/Rakib")["message"])
    def test_add(self):
        self.assertEqual(self.get("/add?a=2&b=3")["result"], 5)

if __name__ == "__main__":
    unittest.main()