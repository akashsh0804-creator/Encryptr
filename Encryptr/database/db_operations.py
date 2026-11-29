"""Safe, parameterized operations for the file-operation history."""
from database.db_connection import get_connection


def add_file_operation(operation, file_name, algorithm, status,
                       input_size=None, output_size=None):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """INSERT INTO file_operations
               (operation, file_name, algorithm, status, input_size, output_size)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (operation, file_name, algorithm, status, input_size, output_size),
        )
        connection.commit()
        cursor.close()
    finally:
        connection.close()


def get_recent_operations(limit=100):
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            """SELECT id, operation, file_name, algorithm, status,
                      input_size, output_size, created_at
               FROM file_operations
               ORDER BY created_at DESC, id DESC
               LIMIT %s""",
            (int(limit),),
        )
        rows = cursor.fetchall()
        cursor.close()
        return rows
    finally:
        connection.close()
