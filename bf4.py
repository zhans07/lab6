import time
import math

num = int(input("Enter a number: "))
msec = int(input("Enter milliseconds: "))

seconds = msec / 1000  
time.sleep(seconds)             

result = math.sqrt(num)         

print("Square root of", num, "after", msec, "miliseconds is", result)
