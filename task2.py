import os

path = "C:/Users/zhans/Desktop/pp2lab6"

print(os.path.exists(path))
print(os.access(path, os.R_OK))
print(os.access(path, os.W_OK))
print(os.access(path, os.X_OK))
