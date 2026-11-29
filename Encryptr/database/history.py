"""Best-effort operation-history logging helpers."""
from database.db_operations import add_file_operation


def log_text_operation(operation, algorithm, status="SUCCESS"):
    try:
        add_file_operation(operation, "TEXT INPUT", algorithm, status)
        return True
    except Exception:
        # The encryption/decryption result must remain usable if MySQL is offline.
        return False
