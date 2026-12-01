#1

sum=lambda m,n:n+m
print(sum(10,20))

#2

square=lambda n:n*n
print(square(6))


#3

cube=lambda n:n*n*n
print(cube(3))


#4

even_odd=lambda n:"even"if n%2==0 else "odd"
print(even_odd(9))


#5

greater_num=lambda a,b:a if a>b else b
print(greater_num(34,38))


#6

fahrenheit=lambda celsius:(celsius*9/5)+32
print(fahrenheit(37))


#7

length=lambda n:len(n)
print(length("cataaa"))


#8

upper_case=lambda n:n.upper()
print(upper_case("python"))


#9

last_charcater=lambda n:n[-1]
print(last_charcater("shivam"))


#10

discount=10
final_price=lambda original_price:original_price-(original_price*discount/100)
print(final_price(1000))


