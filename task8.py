import os

path = "C:/Users/zhans/Desktop/pp2lab6/test.txt"


if os.path.exists(path):
    
    if os.access(path, os.W_OK):
        os.remove(path)  
        print("File deleted successfully.")
    else:
        print("File exists but you don't have permission to delete it.")
else:
    print("File does not exist.")
