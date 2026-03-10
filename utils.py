# -*- coding: utf-8 -*-
"""
utils.py  --  SKELETON
=======================
Reusable decorators and generator utilities.

Demonstrates:
  - @timer   decorator  -- measures wall-clock time of any function
  - @logged  decorator  -- prints function entry/exit with arguments
  - @retry   decorator  -- retries a function on failure
  - chunk_generator     -- generic iterable chunker (generator)
  - flatten             -- recursive generator to flatten nested lists

Status: IN PROGRESS
"""

import time
import functools


# ---------------------------------------------------------------------------
# Decorators
# ---------------------------------------------------------------------------

def timer(func):
    """
    Decorator: measure and print the wall-clock time of the wrapped function.

    Usage:
        @timer
        def my_function(): ...
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO: record start time, call func, record end time, print elapsed
        pass
    return wrapper


def logged(func):
    """
    Decorator: print function name and arguments on entry, and confirm on exit.

    Usage:
        @logged
        def my_function(): ...
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO: print entry message, call func, print exit message
        pass
    return wrapper


def retry(max_attempts: int = 3, delay: float = 1.0, exceptions=(Exception,)):
    """
    Decorator factory: retry the wrapped function up to max_attempts times
    on any listed exception, waiting delay seconds between tries.

    Usage:
        @retry(max_attempts=3, delay=2.0)
        def my_function(): ...
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # TODO: loop up to max_attempts, catch exceptions, sleep between tries
            pass
        return wrapper
    return decorator


# ---------------------------------------------------------------------------
# Generators
# ---------------------------------------------------------------------------

def chunk_generator(iterable, chunk_size: int = 10):
    """
    Yield successive non-overlapping chunks of chunk_size from iterable.

    Example:
        list(chunk_generator(range(25), 10))
        --> [[0..9], [10..19], [20..24]]
    """
    # TODO: accumulate items into a chunk list, yield when full
    pass


def flatten(nested):
    """
    Recursively flatten an arbitrarily nested list/tuple into scalar values.

    Example:
        list(flatten([1, [2, [3, 4]], 5]))
        --> [1, 2, 3, 4, 5]
    """
    # TODO: iterate nested, recurse if item is list/tuple, else yield item
    pass
