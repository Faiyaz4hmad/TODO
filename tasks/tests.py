"""
Tests for task API endpoints.
"""
import json
import logging
from django.test import TestCase, Client
from django.urls import reverse
from .db_utils import (
    init_database, get_all_tasks, get_task_by_id,
    create_task, update_task, delete_task
)

logger = logging.getLogger('tasks')


class TaskAPITestCase(TestCase):
    """Test cases for Task API endpoints."""
    
    def setUp(self):
        """Set up test client and initialize database."""
        self.client = Client()
        try:
            init_database()
        except Exception as e:
            logger.error(f"Error initializing database in setUp: {str(e)}")
    
    def test_create_task_api(self):
        """Test creating a task via API."""
        url = reverse('task_list_api')
        data = {
            'title': 'Test Task',
            'description': 'This is a test task',
            'due_date': '2024-12-31',
            'status': 'pending'
        }
        response = self.client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.content)
        self.assertIn('task', response_data)
        self.assertEqual(response_data['task']['title'], 'Test Task')
    
    def test_create_task_api_missing_title(self):
        """Test creating a task without title should fail."""
        url = reverse('task_list_api')
        data = {
            'description': 'This is a test task without title'
        }
        response = self.client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertIn('error', response_data)
    
    def test_get_all_tasks_api(self):
        """Test retrieving all tasks via API."""
        # Create a task first
        create_task('Task 1', 'Description 1', '2024-12-31', 'pending')
        create_task('Task 2', 'Description 2', '2024-12-30', 'in_progress')
        
        url = reverse('task_list_api')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        response_data = json.loads(response.content)
        self.assertIn('tasks', response_data)
        self.assertGreaterEqual(len(response_data['tasks']), 2)
    
    def test_get_task_by_id_api(self):
        """Test retrieving a single task by ID via API."""
        task_id = create_task('Test Task', 'Test Description', '2024-12-31', 'pending')
        url = reverse('task_detail_api', args=[task_id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        response_data = json.loads(response.content)
        self.assertIn('task', response_data)
        self.assertEqual(response_data['task']['id'], task_id)
        self.assertEqual(response_data['task']['title'], 'Test Task')
    
    def test_get_nonexistent_task_api(self):
        """Test retrieving a non-existent task should return 404."""
        url = reverse('task_detail_api', args=[99999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
        response_data = json.loads(response.content)
        self.assertIn('error', response_data)
    
    def test_update_task_api(self):
        """Test updating a task via API."""
        task_id = create_task('Original Title', 'Original Description', '2024-12-31', 'pending')
        url = reverse('task_detail_api', args=[task_id])
        data = {
            'title': 'Updated Title',
            'status': 'completed'
        }
        response = self.client.put(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        response_data = json.loads(response.content)
        self.assertEqual(response_data['task']['title'], 'Updated Title')
        self.assertEqual(response_data['task']['status'], 'completed')
    
    def test_update_nonexistent_task_api(self):
        """Test updating a non-existent task should return 404."""
        url = reverse('task_detail_api', args=[99999])
        data = {'title': 'Updated Title'}
        response = self.client.put(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 404)
        response_data = json.loads(response.content)
        self.assertIn('error', response_data)
    
    def test_delete_task_api(self):
        """Test deleting a task via API."""
        task_id = create_task('Task to Delete', 'This will be deleted', '2024-12-31', 'pending')
        url = reverse('task_detail_api', args=[task_id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 200)
        response_data = json.loads(response.content)
        self.assertIn('message', response_data)
        
        # Verify task is deleted
        task = get_task_by_id(task_id)
        self.assertIsNone(task)
    
    def test_delete_nonexistent_task_api(self):
        """Test deleting a non-existent task should return 404."""
        url = reverse('task_detail_api', args=[99999])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 404)
        response_data = json.loads(response.content)
        self.assertIn('error', response_data)
    
    def test_invalid_status_api(self):
        """Test creating a task with invalid status should fail."""
        url = reverse('task_list_api')
        data = {
            'title': 'Test Task',
            'status': 'invalid_status'
        }
        response = self.client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertIn('error', response_data)
    
    def test_invalid_json_api(self):
        """Test sending invalid JSON should return 400."""
        url = reverse('task_list_api')
        response = self.client.post(
            url,
            data='invalid json',
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertIn('error', response_data)


class TaskTemplateTestCase(TestCase):
    """Test cases for template views."""
    
    def setUp(self):
        """Set up test client and initialize database."""
        self.client = Client()
        try:
            init_database()
        except Exception as e:
            logger.error(f"Error initializing database in setUp: {str(e)}")
    
    def test_task_list_template(self):
        """Test task list template renders correctly."""
        create_task('Task 1', 'Description 1', '2024-12-31', 'pending')
        url = reverse('task_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Task 1')
    
    def test_add_task_template(self):
        """Test add task template renders correctly."""
        url = reverse('add_task')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create New Task')


class DatabaseUtilsTestCase(TestCase):
    """Test cases for database utility functions."""
    
    def setUp(self):
        """Initialize database for tests."""
        try:
            init_database()
        except Exception as e:
            logger.error(f"Error initializing database in setUp: {str(e)}")
    
    def test_create_task(self):
        """Test creating a task in database."""
        task_id = create_task('Test Task', 'Test Description', '2024-12-31', 'pending')
        self.assertIsNotNone(task_id)
        task = get_task_by_id(task_id)
        self.assertIsNotNone(task)
        self.assertEqual(task['title'], 'Test Task')
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks from database."""
        create_task('Task 1', 'Description 1', '2024-12-31', 'pending')
        create_task('Task 2', 'Description 2', '2024-12-30', 'in_progress')
        tasks = get_all_tasks()
        self.assertGreaterEqual(len(tasks), 2)
    
    def test_update_task(self):
        """Test updating a task in database."""
        task_id = create_task('Original Title', 'Original Description', '2024-12-31', 'pending')
        updated = update_task(task_id, title='Updated Title', status='completed')
        self.assertTrue(updated)
        task = get_task_by_id(task_id)
        self.assertEqual(task['title'], 'Updated Title')
        self.assertEqual(task['status'], 'completed')
    
    def test_delete_task(self):
        """Test deleting a task from database."""
        task_id = create_task('Task to Delete', 'This will be deleted', '2024-12-31', 'pending')
        deleted = delete_task(task_id)
        self.assertTrue(deleted)
        task = get_task_by_id(task_id)
        self.assertIsNone(task)
