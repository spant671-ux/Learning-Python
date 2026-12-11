# Decorators in Python
# A decorator is a function that takes another function as an argument,
# adds extra behavior before/after it runs (via an inner wrapper function),
# and returns the enhanced function — without modifying the original function's code.

import time


# --- 1. Basic Decorator (No Arguments) ---
def my_decorator(func):
    # Inner wrapper function that extends 'func'
    def wrapper():
        print("Before the function runs...")
        func()
        print("After the function runs...\n")
    return wrapper


# Applying the decorator using '@' syntactic sugar
# Equivalent to: say_hello = my_decorator(say_hello)
@my_decorator
def say_hello():
    print("Hello, Python!")


say_hello()


# --- 2. Decorator with Arguments (*args, **kwargs) ---
# Using *args and **kwargs lets the wrapper accept any number of positional or keyword arguments,
# and returning 'result' preserves the original function's return value.
def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling '{func.__name__}' with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"'{func.__name__}' returned: {result}\n")
        return result
    return wrapper


@log_call
def add(a, b):
    return a + b


add(10, 20)


# --- 3. Practical Example: Execution Timer Decorator ---
# Measures how long a function takes to execute.
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"'{func.__name__}' executed in {end - start:.4f} seconds")
        return result
    return wrapper


@timer
def slow_task():
    time.sleep(0.5)
    print("Task finished!")


slow_task()
