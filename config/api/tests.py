from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Task

class TaskAPITestCase(APITestCase):

    def setUp(self):
        # Create two test users
        self.user1 = User.objects.create_user(username="user1", password="Password123!")
        self.user2 = User.objects.create_user(username="user2", password="Password123!")
        
        # Create a task for user1
        self.task1 = Task.objects.create(
            owner=self.user1,
            title="User 1 Task",
            priority="HIGH"
        )

    def test_unauthenticated_access_denied(self):
        """Unauthenticated requests to tasks list should return 401."""
        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_can_create_task(self):
        """Authenticated users should be able to create tasks."""
        self.client.force_authenticate(user=self.user1)
        data = {"title": "New Task", "priority": "MEDIUM"}
        response = self.client.post(reverse('task-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 2)

    def test_user_isolation(self):
        """User 2 should NOT see tasks created by User 1."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Results should be empty for user2
        self.assertEqual(response.data['count'], 0)