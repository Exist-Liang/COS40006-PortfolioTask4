import platform
import os

print("Hello from Python CLI inside Docker!")
print("Python version:", platform.python_version())
print("Operating System:", platform.system(), platform.release())
print("Current Working Directory:", os.getcwd())
print("Environment Variables:", dict(list(os.environ.items())[:5]))