import functools
from datetime import datetime

LOG_FILE = "operations.log"


def _write_log(message: str) -> None:
    line = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}"
    
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(line + "\n")


def _safe_write_log(message: str) -> None:
    try:
        _write_log(message)

    except OSError:
        pass


def log_operation(func):
    """Logs every call of the decorated function (success or failure)."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        operation = func.__name__
        
        try:
            result = func(*args, **kwargs)
        
        except Exception as error:
            _safe_write_log(f"FAILED  {operation} -> {type(error).__name__}: {error}")
            raise  
        
        _safe_write_log(f"SUCCESS {operation}")
        
        return result

    return wrapper
