import json

from django.test import TestCase

from .models import TaskModel
from authentication.models import User


class TaskListCRUDTests(TestCase):

    # Main URL of the Todo application
    url = "/"

    def setUp(self):
        """
        Create or retrieve the default user before each test.
        """
        self.user, created = User.objects.get_or_create(
            username="default"
        )

    def create_task(
        self,
        title="Test task",
        description="Test description",
        is_done=False
    ):
        """
        Create a task directly in the database.
        """
        return TaskModel.objects.create(
            title=title,
            discription=description,
            is_done=is_done,
            user=self.user
        )

    def post_task(self, title, description="Description"):
        """
        Send a POST request to create a task.
        """
        return self.client.post(
            self.url,
            data=json.dumps({
                "title": title,
                "description": description
            }),
            content_type="application/json"
        )

    # --------------------------------------------------
    # TC-01: Create task with valid title
    # Technique: Equivalence Partitioning (EP)
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC01_create_task_with_valid_title(self):

        response = self.post_task("Buy groceries")

        self.assertEqual(response.status_code, 200)

        task = TaskModel.objects.get(title="Buy groceries")

        self.assertEqual(
            task.discription,
            "Description"
        )

        self.assertFalse(task.is_done)

    # --------------------------------------------------
    # TC-02: Create task with empty title
    # Technique: Equivalence Partitioning (EP)
    # Scenario: Negative
    # --------------------------------------------------

    def test_TC02_reject_empty_title(self):

        response = self.post_task("")

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            TaskModel.objects.count(),
            0
        )

    # --------------------------------------------------
    # TC-03: Create task with whitespace-only title
    # Technique: Equivalence Partitioning (EP)
    # Scenario: Negative
    # --------------------------------------------------

    def test_TC03_reject_whitespace_only_title(self):

        response = self.post_task("   ")

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            TaskModel.objects.count(),
            0
        )

    # --------------------------------------------------
    # TC-04: Create task with 149 characters
    # Technique: Boundary Value Analysis (BVA)
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC04_accept_title_with_149_characters(self):

        title = "A" * 149

        response = self.post_task(title)

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            TaskModel.objects.filter(title=title).exists()
        )

    # --------------------------------------------------
    # TC-05: Create task with 150 characters
    # Technique: Boundary Value Analysis (BVA)
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC05_accept_title_with_150_characters(self):

        title = "A" * 150

        response = self.post_task(title)

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            TaskModel.objects.filter(title=title).exists()
        )

    # --------------------------------------------------
    # TC-06: Create task with 151 characters
    # Technique: Boundary Value Analysis (BVA)
    # Scenario: Negative
    # --------------------------------------------------

    def test_TC06_reject_title_with_151_characters(self):

        title = "A" * 151

        response = self.post_task(title)

        self.assertEqual(response.status_code, 400)

        self.assertFalse(
            TaskModel.objects.filter(title=title).exists()
        )

    # --------------------------------------------------
    # TC-07: Display incomplete tasks
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC07_display_only_incomplete_tasks(self):

        self.create_task(
            title="Pending task",
            is_done=False
        )

        self.create_task(
            title="Completed task",
            is_done=True
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "Pending task"
        )

        self.assertNotContains(
            response,
            "Completed task"
        )

    # --------------------------------------------------
    # TC-08: Update an existing task
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC08_update_task_title_and_description(self):

        task = self.create_task()

        response = self.client.put(
            self.url,
            data=json.dumps({
                "id": task.id,
                "title": "Updated title",
                "description": "Updated description"
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        task.refresh_from_db()

        self.assertEqual(
            task.title,
            "Updated title"
        )

        self.assertEqual(
            task.discription,
            "Updated description"
        )

    # --------------------------------------------------
    # TC-09: Change task completion status
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC09_toggle_task_completion_status(self):

        task = self.create_task(
            is_done=False
        )

        response = self.client.put(
            self.url,
            data=json.dumps({
                "id": task.id,
                "toggle_done": True
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        task.refresh_from_db()

        self.assertTrue(task.is_done)

    # --------------------------------------------------
    # TC-10: Delete an existing task
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC10_delete_existing_task(self):

        task = self.create_task()

        response = self.client.delete(
            self.url,
            data=json.dumps({
                "id": task.id
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            TaskModel.objects.filter(
                id=task.id
            ).exists()
        )

    # --------------------------------------------------
    # TC-11: Update task with invalid ID
    # Technique: Equivalence Partitioning (EP)
    # Scenario: Negative
    # --------------------------------------------------

    def test_TC11_update_task_with_nonexistent_id(self):

        self.client.raise_request_exception = False

        response = self.client.put(
            self.url,
            data=json.dumps({
                "id": 999999,
                "title": "Should not be saved",
                "description": ""
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 404)

        self.assertFalse(
            TaskModel.objects.filter(
                title="Should not be saved"
            ).exists()
        )

    # --------------------------------------------------
    # TC-12: Check database persistence
    # Scenario: Positive
    # --------------------------------------------------

    def test_TC12_task_persists_after_new_request(self):

        response = self.post_task("Persistent task")

        self.assertEqual(response.status_code, 200)

        # Simulate reloading the task list
        list_response = self.client.get(self.url)

        self.assertEqual(
            list_response.status_code,
            200
        )

        self.assertContains(
            list_response,
            "Persistent task"
        )

        self.assertTrue(
            TaskModel.objects.filter(
                title="Persistent task",
                user=self.user
            ).exists()
        )





class TaskPriorityTests(TestCase):

    url = "/"

    def setUp(self):
        self.user, _ = User.objects.get_or_create(username="default")

    def send(self, method, payload):
        return method(
            self.url,
            data=json.dumps(payload),
            content_type="application/json"
        )

    # TC-13: a new task gets Medium priority by default
    def test_TC13_new_task_has_medium_priority(self):
        response = self.send(self.client.post, {"title": "Default priority"})

        self.assertEqual(response.status_code, 200)
        task = TaskModel.objects.get(title="Default priority")
        self.assertEqual(task.priority, "medium")

    # TC-14: change Medium to High, then check database and task list
    def test_TC14_edit_priority_to_high(self):
        task = TaskModel.objects.create(title="Edit me", user=self.user)
        self.assertEqual(task.priority, "medium")

        response = self.send(self.client.put, {
            "id": task.id,
            "title": "Edit me",
            "description": "",
            "priority": "high"
        })

        self.assertEqual(response.status_code, 200)
        task.refresh_from_db()
        self.assertEqual(task.priority, "high")

        page = self.client.get(self.url)
        self.assertContains(
            page, f'data-task-id="{task.id}" data-priority="high"'
        )
        self.assertContains(page, 'class="priority priority-high"')

    # TC-15: an invalid priority is rejected
    def test_TC15_reject_invalid_priority(self):
        response = self.send(
            self.client.post, {"title": "Bad", "priority": "urgent"}
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(TaskModel.objects.count(), 0)