#1

num=(10,20,30,40,50)
print(num)


#2

details=("shivam",19,"nawada")
print(details)


#3

fruits=("apple","kiwi","banana","custard","pear","grapes")
print(fruits[0])
print(fruits[2])
print(fruits[5])


#4

num=(1,2,3,4,5,6,7,8,9,10)
print(num[2:7])


#5

num=(1,2,3,4,5,6,7,8,9,10)
print(num[::-1])


#6

names1=("shivam","sahil","raja")
names2=("rani","sonam")
print(names1+names2)


#7

names1=("shivam","sahil","raja")
print(names1*3)


#8

num=(10,20,30,40,50,60)
print(50 in num)


#9

num=(10,20,30,40,50,60,10,70,10)
print(num.count(10))


#10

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


#11

names1=("shivam","sahil","raja")
for i in range(len(names1)):
    print(names1[i])


#12

num=(12)
print(type(num))   ## THE DATA TYPE IS INTEGER.


#13

names1=("shivam","sahil","raja")
names1[1]="raju"
print(names1)      ##TypeError: 'tuple' object does not support item assignment


#14

name,age,marks=("shivam",19,93)
print(name)
print(age)
print(marks)

#15

num1=10
num2=20
num1,num2=num2,num1
print(num1)
print(num2)