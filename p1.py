num=input("enter\n")
if num == num[::-1]:
	print("This is palindrom")
else:
	print("this is not palindrom")




a=int(input("Enter the number\n"))
if a>0:
	print("the number is positive")
else:
	print("the number is negative")



a=list(range(-21,22))
pos=[]
neg=[]
zero=[]
for i in a:
	if i>0:
		pos.append(i)
	elif i<0:
		neg.append(i)
	else:
		zero.append(i)

print("+ve--->",pos)
print("-ve---",neg)
print("zero--->",zero)

