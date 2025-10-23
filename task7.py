
source_file = "zhanss.txt"
destination_file = "rrr.txt"

with open(source_file, "r") as src:        
    data = src.read()                      

with open(destination_file, "w") as dest: 
    dest.write(data)                     
