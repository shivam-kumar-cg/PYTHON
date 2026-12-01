# #1

# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)

# """2
#    1
#    stop
#    1
#    2"""

# #2

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)
# """In this case recursion stop because of it will never match the base case"""

# #3

# def count(n):
#     if n == 0:
#         return

#     count(n - 1)
# count(2) 

# """In the question on 35th line is was written n+1 ;it will never match the base case"""

# #4

# def answer(n):
#     if n == 0:
#         return 0

#     return n + answer(n - 1)

# print(answer(3))

# """In line no.6 we should add return before the code """

# #5

# def countdown(n):
#     if n==0:
#         return "done!"
#     print(n)
#     return countdown(n-1)
# print(countdown(3))    

# #6

# def count_up(n):
#     if n == 0:
#         return

#     count_up(n - 1)
#     print(n)


# count_up(4)

# #7

# count=0
# def sum_to(n):
#     global count
#     count+=n
#     if n==10:
#         return
#     sum_to(n+1)
# sum_to(1)
# print(count)

# #8

# count=1
# def factorial(n):
#     global count
#     count*=n
#     if n==10:
#         return
#     factorial(n+1)
# factorial(1)
# print(count) 

# #9

# sum=0
# def sum_digit(n):
#     global sum
#     sum+=n%10
#     if n<=0:
#         return
#     sum_digit(n//10)
# sum_digit(188) 
# print(sum) 

# #10

# def power(m,n):
#     if n==0:
#         return 1
#     return m*power(m,n-1)
# print(power(10,4))

# #11

# count=0
# def count_digit(n):
#     global count
#     if n<=0:
#         return 1+count
    
#     count+=1
#     count_digit(n//10)
#     return count
    
# print(count_digit(546570))


# #12

# def reverse_text(text):
#     if text == "":
#         return ""

#     return reverse_text(text[1:]) + text[0]

# print(reverse_text("cat"))


# #13

# def fibonacci(n):
#     if n == 0:
#         return 0

#     if n == 1:
#         return 1

#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(6))    


# #14

# def max_digit(n):
#     if n < 10:
#         return n

#     last = n % 10
#     remaining = max_digit(n // 10)

#     if last > remaining:
#         return last
#     else:
#         return remaining


# print(max_digit(4729))


# #15

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)

# print(mystery(4))


# #16

# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)

# print(factorial(4))


# #17

# def stop_at_zero(n):
#     if n == 0:
#         return

#     print(n)
#     stop_at_zero(n - 1)

# stop_at_zero(5)


#18

"""For loop is consider better than Recursion because after many call backs in recursion it can give recursion error whereas loop will not give error.So in loop you can run it as many times you want."""



