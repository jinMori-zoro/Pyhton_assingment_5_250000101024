# Question 42: Write a program to display the name and other available information of a file using appropriate file-related functions.

import os
import time

filename = "sample.txt"

if os.path.exists(filename):
    stat = os.stat(filename)
    print(f"File Name     : {os.path.basename(filename)}")
    print(f"Absolute Path : {os.path.abspath(filename)}")
    print(f"Size in bytes : {stat.st_size} bytes")
    print(f"Last modified : {time.ctime(stat.st_mtime)}")
    print(f"Created time  : {time.ctime(stat.st_ctime)}")
