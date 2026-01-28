"""
This module handles the logic for our task management system. 
It includes both the API endpoints and the views for rendering our web pages.
Note: We've opted for raw SQL queries here instead of using the Django ORM 
to keep things lightweight and demonstrate direct database interaction.
"""

import json
import logging
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .db_utils import (
    init_database, get_all_tasks, get_task_by_id,
    create_task, update_task, delete_task
)

logger = logging.getLogger('tasks')


# Setting up the database when the app starts.
# This ensures our 'tasks' table is ready to go as soon as the server is up.
try:
    init_database()
    logger.info("Database initialized successfully.")
except Exception as e:
    logger.error(f"Something went wrong during DB initialization: {str(e)}")



# Template Views
def task_list_view(request):
    """
    Shows the main dashboard with all current tasks.
    It fetches data using our custom SQL utility and sends it over to the template.
    """
    try:
        tasks = get_all_tasks()
        return render(request, 'tasks/task_list.html', {'tasks': tasks})

    except Exception as e:
        logger.error(f"Error rendering task list view: {str(e)}")
        return render(request, 'tasks/error.html', {
            'error_message': 'Failed to load tasks. Please try again later.'
        }, status=500)


def add_task_view(request):
    """Render the add task page."""
    return render(request, 'tasks/add_task.html')


# API Views
@csrf_exempt
@require_http_methods(["GET", "POST"])
def task_list_api(request):
    """
    Our main API hub for tasks. 
    - GET: Gives you a list of everything in the system.
    - POST: Takes in some JSON and adds a new task to the list.
    """
    try:
        if request.method == 'GET':
            tasks = get_all_tasks()
            logger.info(f"Fetched {len(tasks)} tasks via API.")
            return JsonResponse({'tasks': tasks}, status=200)

        
        elif request.method == 'POST':
            try:
                data = json.loads(request.body)
                title = data.get('title')
                
                if not title:
                    logger.warning("API: Attempted to create task without title")
                    return JsonResponse(
                        {'error': 'Title is required'}, 
                        status=400
                    )
                
                description = data.get('description')
                due_date = data.get('due_date')
                status = data.get('status', 'pending')
                
                if status not in ['pending', 'in_progress', 'completed']:
                    logger.warning(f"API: Invalid status '{status}' provided")
                    return JsonResponse(
                        {'error': 'Status must be one of: pending, in_progress, completed'}, 
                        status=400
                    )
                
                task_id = create_task(title, description, due_date, status)
                task = get_task_by_id(task_id)
                logger.info(f"API: Created task with ID {task_id}")
                return JsonResponse({'task': task}, status=201)
            
            except json.JSONDecodeError:
                logger.error("API: Invalid JSON in request body")
                return JsonResponse({'error': 'Invalid JSON'}, status=400)
            except Exception as e:
                logger.error(f"API: Error creating task: {str(e)}")
                return JsonResponse({'error': str(e)}, status=500)
    
    except Exception as e:
        logger.error(f"API: Unexpected error in task_list_api: {str(e)}")
        return JsonResponse({'error': 'Internal server error'}, status=500)


@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def task_detail_api(request, task_id):
    """
    Handles operations on a specific task.
    Supports viewing details, updating fields, or removing the task entirely.
    """
    try:
        if request.method == 'GET':
            task = get_task_by_id(task_id)
            if task:
                logger.info(f"Looking up task ID: {task_id}")
                return JsonResponse({'task': task}, status=200)
            else:
                logger.warning(f"Task {task_id} wasn't found.")
                return JsonResponse({'error': 'Task not found'}, status=404)

        
        elif request.method == 'PUT':
            try:
                data = json.loads(request.body)
                title = data.get('title')
                description = data.get('description')
                due_date = data.get('due_date')
                status = data.get('status')
                
                if status and status not in ['pending', 'in_progress', 'completed']:
                    logger.warning(f"API: Invalid status '{status}' provided")
                    return JsonResponse(
                        {'error': 'Status must be one of: pending, in_progress, completed'}, 
                        status=400
                    )
                
                updated = update_task(task_id, title, description, due_date, status)
                if updated:
                    task = get_task_by_id(task_id)
                    logger.info(f"API: Updated task with ID {task_id}")
                    return JsonResponse({'task': task}, status=200)
                else:
                    logger.warning(f"API: Task with ID {task_id} not found for update")
                    return JsonResponse({'error': 'Task not found'}, status=404)
            
            except json.JSONDecodeError:
                logger.error("API: Invalid JSON in request body")
                return JsonResponse({'error': 'Invalid JSON'}, status=400)
            except Exception as e:
                logger.error(f"API: Error updating task {task_id}: {str(e)}")
                return JsonResponse({'error': str(e)}, status=500)
        
        elif request.method == 'DELETE':
            deleted = delete_task(task_id)
            if deleted:
                logger.info(f"API: Deleted task with ID {task_id}")
                return JsonResponse({'message': 'Task deleted successfully'}, status=200)
            else:
                logger.warning(f"API: Task with ID {task_id} not found for deletion")
                return JsonResponse({'error': 'Task not found'}, status=404)
    
    except Exception as e:
        logger.error(f"API: Unexpected error in task_detail_api: {str(e)}")
        return JsonResponse({'error': 'Internal server error'}, status=500)
