"""MySQL connection factory. Configure using environment variables."""
import os


def get_connection():
    try:
        import mysql.connector
    except ImportError as exc:
        raise RuntimeError(
            "MySQL connector is not installed. Run: pip install mysql-connector-python"
        ) from exc
    return mysql.connector.connect(
        host=os.getenv("ENCRYPTR_DB_HOST", "localhost"),
        port=int(os.getenv("ENCRYPTR_DB_PORT", "3306")),
        user=os.getenv("ENCRYPTR_DB_USER", "root"),
        password=os.getenv("ENCRYPTR_DB_PASSWORD", ""),
        database=os.getenv("ENCRYPTR_DB_NAME", "encryptr"),
        connection_timeout=5,
    )
