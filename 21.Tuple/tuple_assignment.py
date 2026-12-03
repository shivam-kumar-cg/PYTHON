#1

num=(4,7,9)
print(num)


#2

color=("red", "blue", "green", "yellow")
print(color[0])
print(color[3])


#3

num=(12, 5, 8, 20, 3)
print(num[1])


#4

fruits=("apple", "mango", "pear")
for i in range(len(fruits)):
    if fruits[i]=="mango":
        print(True)
        break
else:
    print(False)   


#5

num=(2, 4, 6, 8, 10, 12)
print(num[1:4])


#6

num1=(1,3,5)
num2=(2,4)
print(num1+num2)


#7

word=("ha", "ho")
num=3
print(word*3)


8

num=(5, 2, 5, 7, 5, 9)
count=0
for i in range(len(num)):
    if num[i]==5:
        count+=1
print(count)   


#9


num=(14, 3, 9, 6)
largest_num=0
smallest_no=num[0]
sum=0
for i in range(len(num)):
    sum+=num[i]
    if num[i]>largest_num:
        largest_num=num[i]
    if num[i]  < smallest_no:
        smallest_no=num[i]  
print(sum)
print(largest_num)
print(smallest_no)      


#10

name,age,city=("Mina", 21, "Pune")
print(name)
print(age)
print(city)


#11

num=(3, 6, 9, 12, 15)
print(num[::-1])


#12

first,*middle,last=(10, 20, 30, 40, 50)
print(first)
print((middle))
print(last)


#13

num=(8, 4, 6, 4, 2)
print(num.index(4))


#14

num1=(5, 10, 15, 20)
num2=(25,)
print(num1+num2)


#15

num1=10
num2=20
num1,num2=num2,num1
print(num1)
print(num2)







        