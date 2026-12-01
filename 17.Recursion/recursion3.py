#1

def fun(n):
    if n==0:
        return
    print("hello")
    return fun(n-1)
fun(3)


#2

def even_num(n):
    if n==0:
        return
    if n%2==0:
        print(n)
    return even_num(n-1)
even_num(8)  


#3

count=0
def odd_num(n):
    global count
    if n==0:
        return 
    if n%2==1:
        count+=n
    return odd_num(n-1)  
odd_num(9)  
print(count)


#4

count=0
def count_num(m,n):
    global count
    if n<10:
        return count+1
    if n%10==m:
        count+=1
    return count_num(m,n//10)
count_num(3,373637)
print(count)    


#5

product=1
def product_digit(n):
    global product
    if n<10:
        return product*n
    product*=n%10
    return product_digit(n//10)
product_digit(126)
print(product)


#6

def first_digit(n):
    if n<10:
        return n
    return first_digit(n//10)
print(first_digit(84))


#7

def count_num(m,n):
    if n<10:
        return n
    if n%10==m:
        return print("target found")
    count_num(n//10)
count_num(5,5675)  


#8

count=0
def string_count(n):
    global count
    if n=="":
        return
    count+=1
    return string_count(n[1:])
string_count("cat")
print(count)


#9

count=0
def vowel_count(n):
    global count
    if n=="":
        return
    if n[0]=="a"or n[0]=="e" or n[0]=="i" or n[0]=="o" or n[0]=="u":
        count+=1
    return vowel_count(n[1:])  
vowel_count("aeiiyuyiuou")
print(count)  


#10
