import unittest
import os
import sys

src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
sys.path.insert(0, src_path)

from app import app, tasks

print(sys.path)

class FlaskApiTests(unittest.TestCase):
    def setUp(self):
        # Configure app for testing and create a test client
        app.config["TESTING"] = True
        self.client = app.test_client()
        
        # Reset the in-memory data before each test for isolation
        tasks.clear()
        tasks.extend([
            {"id": 1, "title": "Learn Flask", "done": False},
            {"id": 2, "title": "Write unit tests", "done": False}
        ])

    def test_health_check(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "healthy"})
    
    # def test_health_check_pro(self):
        # response = self.client.get("/health_pro")
        # self.assertEqual(response.status_code, 200)
        # self.assertEqual(response.get_json(), {"status": "Pro endpoint is healthy"})
    
    # def test_health_check_pro_max(self):
        # response = self.client.get("/health_pro_max")
        # self.assertEqual(response.status_code, 200)
        # self.assertEqual(response.get_json(), {"status": "Pro max endpoint is healthy"})

    # def test_get_tasks(self):
        # response = self.client.get("/tasks")
        # data = response.get_json()
        
        # self.assertEqual(response.status_code, 200)
        # self.assertEqual(len(data["tasks"]), 2)
        # self.assertEqual(data["tasks"][0]["title"], "Learn Flask")

    def test_create_task_success(self):
        payload = {"title": "Deploy API"}
        response = self.client.post("/tasks", json=payload)
        data = response.get_json()
        
        self.assertEqual(response.status_code, 201)
        self.assertEqual(data["id"], 3)
        self.assertEqual(data["title"], "Deploy API")
        self.assertFalse(data["done"])

    def test_create_task_missing_title(self):
        response = self.client.post("/tasks", json={})
        data = response.get_json()
        
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", data)

if __name__ == "__main__":
    unittest.main()