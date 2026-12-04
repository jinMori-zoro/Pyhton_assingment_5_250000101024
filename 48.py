# Question 48: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

path = "sample.txt"

print(f"Does '{path}' exist? -> {os.path.exists(path)}")
if os.path.exists(path):
    print(f"Size of '{path}': {os.path.getsize(path)} bytes")
