"""
This file contains the core database logic. 
We're using raw SQL here to give us full control over the queries.
"""

import logging
from django.db import connection
from datetime import datetime

logger = logging.getLogger('tasks')


def init_database():
    """
    Creates the 'tasks' table if it doesn't already exist. 
    Think of this as our initial setup script.
    """

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    due_date TEXT,
                    status TEXT NOT NULL DEFAULT 'pending',
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
            logger.info("Database table 'tasks' initialized successfully")
    except Exception as e:
        logger.error(f"Error initializing database: {str(e)}")
        raise


def get_all_tasks():
    """
    Grabs every task from the database, newest first.
    We convert the raw rows into dictionaries so they're easier to work with.
    """

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, title, description, due_date, status, created_at, updated_at
                FROM tasks
                ORDER BY created_at DESC
            """)
            columns = [col[0] for col in cursor.description]
            tasks = [dict(zip(columns, row)) for row in cursor.fetchall()]
            logger.info(f"Retrieved {len(tasks)} tasks from database")
            return tasks
    except Exception as e:
        logger.error(f"Error retrieving tasks: {str(e)}")
        raise


def get_task_by_id(task_id):
    """Retrieve a single task by ID."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, title, description, due_date, status, created_at, updated_at
                FROM tasks
                WHERE id = %s
            """, [task_id])
            row = cursor.fetchone()
            if row:
                columns = [col[0] for col in cursor.description]
                task = dict(zip(columns, row))
                logger.info(f"Retrieved task with ID {task_id}")
                return task
            logger.warning(f"Task with ID {task_id} not found")
            return None
    except Exception as e:
        logger.error(f"Error retrieving task {task_id}: {str(e)}")
        raise


def create_task(title, description=None, due_date=None, status='pending'):
    """Create a new task in the database."""
    try:
        current_time = datetime.now().isoformat()
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO tasks (title, description, due_date, status, created_at, updated_at)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, [title, description, due_date, status, current_time, current_time])
            task_id = cursor.lastrowid
            logger.info(f"Successfully added task: {title} (ID: {task_id})")
            return task_id

    except Exception as e:
        logger.error(f"Error creating task: {str(e)}")
        raise


def update_task(task_id, title=None, description=None, due_date=None, status=None):
    """Update an existing task in the database."""
    try:
        current_time = datetime.now().isoformat()
        updates = []
        values = []
        
        if title is not None:
            updates.append("title = %s")
            values.append(title)
        if description is not None:
            updates.append("description = %s")
            values.append(description)
        if due_date is not None:
            updates.append("due_date = %s")
            values.append(due_date)
        if status is not None:
            updates.append("status = %s")
            values.append(status)
        
        if not updates:
            logger.warning("Tried to update a task but no new data was provided.")
            return False

        
        updates.append("updated_at = %s")
        values.append(current_time)
        values.append(task_id)
        
        with connection.cursor() as cursor:
            query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = %s"
            cursor.execute(query, values)
            if cursor.rowcount > 0:
                logger.info(f"Updated task with ID {task_id}")
                return True
            logger.warning(f"Task with ID {task_id} not found for update")
            return False
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {str(e)}")
        raise


def delete_task(task_id):
    """Delete a task from the database."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM tasks WHERE id = %s", [task_id])
            if cursor.rowcount > 0:
                logger.info(f"Deleted task with ID {task_id}")
                return True
            logger.warning(f"Task with ID {task_id} not found for deletion")
            return False
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {str(e)}")
        raise

