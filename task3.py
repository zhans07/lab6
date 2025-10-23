import os

path = "C:/Users/zhans/Desktop/pp2lab6/task1.py"

if os.path.exists(path):
    print("Path exists")
    print(os.path.basename(path))
    print(os.path.dirname(path))
else:
    print("Path does not exist")
