import time
import functools


# decorator to time how long a function takes
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO
        pass
    return wrapper


# decorator to print when a function is called and when it returns
def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO
        pass
    return wrapper


# decorator factory - retry a function if it fails
def retry(max_attempts=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # TODO
            pass
        return wrapper
    return decorator


# generator to split a list into chunks
def chunk_generator(iterable, chunk_size=10):
    # TODO
    pass


# flatten a nested list into a flat list
def flatten(nested):
    # TODO
    pass
