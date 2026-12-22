#1

details={
    "name":"shivam",
    "roll_no":19,
    "course":"B.Tech",
    "city":"Nawada"
}
print(details.keys())
print(details.values())


#2

countries={
    "India":"New Delhi",
    "Pakistan":"Islamabad",
    "Bangladesh":"Dakha",
    "Nepal":"Kathmandu",
    "Afganishtan":"Kabul"
}

for country,capital in countries.items():
    print(f"The Capital of {country} is {capital} ")


#3

book = {
    "title": "Python Basics",
    "author": "R. Sharma",
    "price": 450
}

print(book.get("title"))
print(book.get("author"))
print(book.get("price"))
print(book.get("publisher","not avilable"))


#4


cart = {
    "Apple": 5,
    "Banana": 10,
    "Milk": 2,
    "Bread": 3
}

print("Before clear:", cart)
cart.clear()
print("After clear:", cart)


#5

marks = {
    "Maths": 85,
    "Python": 90,
    "JavaScript": 78,
    "DOMS": 88,
    "English": 75
}


max_marks=0
min_marks=100
total=0
count=0
for value in marks.values():
    if value>max_marks:
        max_marks=value
    if value<min_marks:
        min_marks=value   
    total+=value  
    count+=1  
print("max_marks:",max_marks)
print("min_marks:",min_marks)    
print("total:",total) 
print("average:", total/count)


#6

product={
    "book":420,
    "mango":100,
    "Bulb":80,
    "Notebook":"product not found"
}

print(product.get("book"))
print(product.get("Notebook"))


#7

fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
fru=input("Enter fruit name :")
price=int(input("Enter price of fruit :"))

if fru in fruits.keys():
    print("Fruit is avilable")
else:
    print("Fruit is Unavilable")

if price in fruits.values():
    print("Price Avilable")
else:
    print("Price Unavilable")    


#8

employee={
    "Shivam":45000,
    "Sahil":49000,
    "Raja":37000,
    "Anmol":32000,
    "Rishu":39000
}
for name,salary in employee.items():
    if salary>40000:
        print(name)

#9

numbers = {"a": 11, 
           "b": 24,
           "c": 37,
           "d": 48,
           "e": 50
}     

for key,value in numbers.items():
    if value%2==0:
        print("it is the key with even value :",key)
    else:
        print("it is the key with odd value :",key)    


#10

price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}




#11

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

for name,subjects in students.items():
    print(name)
    total=0
    sub=0
    for subject,marks in subjects.items():
        print(subject ,":",marks)
        total+=marks
        sub+=1
    print(f"Total marks of {name} is {total}") 
    print(f"Percentage =",(total/300)*100) 


#12

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

for name,subjects in students.items():
    total=0
    sub=0
    Topper=""
    heighest=0
    for subject,marks in subjects.items():
        total+=marks
        sub+=1
    (f"Total marks of {name} is {total}") 
    (f"Percentage =",(total/300)*100) 
    if (total)>heighest:
        Topper=name
    print(Topper)
        