import time

def audit_timer(func):
    """Decorator using a closure to measure execution duration."""
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start_time
        print(f"⏱️  '{func.__name__}' completed in {elapsed:.4f} seconds.")
        return result
    return wrapper
