# #1

# person={
#     "name":"Asha",
#     "age":19
# }
# print(person)


# #2

# details={
#     "name":"Ravi",
#     "city":"pune"
# }
# print(details["city"])


# #3

# product={
#     "item":"pen",
#     "price":10
# }
# product["price"]=15
# print(product)


# #4

# student={
#     "name":"meena"
# }
# student["course"]="Python"
# print(student)


# #5

# color={
#     'red': '#f00', 'green': '#0f0', 'blue': '#00f'
# }
# color.pop("green")
# print(color)


# #6

# details={'Math': 90, 'Science': 85, 'English': 88}
# for ch,chr in details.items():
#     print(ch,chr)


# #7

# student={'name': 'Arun', 'age': 20}
# print(student.get("address","unknown"))

# #8

# items={'book': 120, 'pen': 15, 'bag': 500}
# total=0
# for ch in items.values():
#     total+=ch
# print(total)    


# #9

# a={'a': 1, 'b': 2}
# b={'b': 5, 'c': 3}
# (a.update(b))
# print(a)


# #10

# words = input("Enter words: ")

# count = {}

# for word in words:
#     if word not in count:
#         count[word] = 1
#     else:
#         count[word] += 1

# print(count)

# #11

# max=0
# topper=""
# details={'Asha': 82, 'Ravi': 95, 'Mina': 88}
# for ch,chr in details.items():
#     if chr>max:
#         max=chr
#         topper=ch
# print(topper,max)


# #12

# student={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# print(student['Asha']['Math'])


# #13

# data = {'Asha': 101, 'Ravi': 102, 'Mina': 103}

# new_data = {}

# for key, value in data.items():
#     new_data[value] = key

# print(new_data)


# #!4

# products={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# for ch,chr in products.items():
#     if chr>=60:
#         print(ch)


#15

students={"sales":["Asha","Ravi"],"Tech":["Meena","Ravi"]}
output={}
for key,value in students.items():
    for name in value:
        if name not in output:
            output[name]=[]
        output[name].append(key)

for key,value in sorted(output.items()):
    print(f"{key}:{" ".join(value)}")




