strr = input("enter your text: ")
low = 0
upper = 0
for i in strr:
    if i.isupper():
        upper+=1
    else:
        low+=1
print("upper case letters: ", upper)
print("lower case letters: ", low)
