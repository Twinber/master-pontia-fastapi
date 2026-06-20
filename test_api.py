import requests
import json
from datetime import datetime, date, timedelta
import unittest

from starlette import status

BASE_URL = "http://localhost:8000/tasks"

class TestTaksAPI(unittest.TestCase):
    """Test suite for TaksAPI"""

    @classmethod
    def setUpClass(cls):
        cls.tomorrow = (datetime.now() + timedelta(days=1)).isoformat()
        cls.yesterday = (datetime.now() - timedelta(days=2)).isoformat()

    def test_crear_task(self):
        """Happy path: Create a task"""
        payload = {
            "title": "Test task",
            "content": "Test task description",
            "deadline" : self.tomorrow,
        }
        response = requests.post(f"{BASE_URL}", json=payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        data = response.json()
        self.assertIn("task_id", data)
        self.assertEqual(data["title"], payload["title"])
        self.assertEqual(data["description"], payload["description"])
        self.assertFalse(data["completed"])

        TestTaksAPI.shared_task_id = data["task_id"]

    def test_create_task_invalid(self):
        """Raise an error for invalid payload"""
        payload = {
            "title": "Task invalid",
            "content": "Task invalid description",
            "deadline" : self.yesterday,
        }

        response = requests.post(f"{BASE_URL}", json=payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("detail", response.json())


    def test_get_task_by_id_success(self):
        """Happy path: Get a task by id"""
        task_id = getattr(self, "shared_task_id", None)
        if not task_id:
            self.skipTest("Task not found")

        response = requests.get(f"{BASE_URL}/{task_id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data["task_id"], task_id)

    def test_get_task_by_id_not_found(self):
        """Raise 404 for task not found"""
        non_existent_uuid = "0"
        response = requests.get(f"{BASE_URL}/{non_existent_uuid}")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_complete_task_success(self):
        """Happy path: Complete task"""
        task_id = getattr(self, "shared_task_id", None)
        if not task_id:
            self.skipTest("Task not found")

        response = requests.get(f"{BASE_URL}/{task_id}/complete")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.json()["completed"])

    def test_get_expired_task(self):
        """Get expired task"""
        response = requests.get(f"{BASE_URL}/expired")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.json(), list)

    def test_delete_task_by_id_success(self):
        """Happy path: Delete a task by id"""
        task_id = getattr(self, "shared_task_id", None)
        if not task_id:
            self.skipTest("Task not found")

        response = requests.delete(f"{BASE_URL}/{task_id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        response404 = requests.get(f"{BASE_URL}/{task_id}")
        self.assertEqual(response404.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_task_by_id_not_found(self):
        """Raise 404 for task not found"""
        non_existent_uuid = "0"
        response = requests.delete(f"{BASE_URL}/{non_existent_uuid}")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

if __name__ == "__main__":
    print("Running tests...")
    unittest.main()
