strr = input("enter your string: ")
a = len(strr)
b = True
for i in range(0,a//2):
    if strr[i]!=strr[a-(i+1)]:
        b=False
        break
if b:
    print("palindrom")   
else:
    print("not palindrom")  