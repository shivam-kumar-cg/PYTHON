# #1

# with open("student.txt","w",encoding="utf-8")as file:
#     file.write("Rahul")


# #2

# file=open("./message.txt","r",encoding="utf-8")
# print(file.read())
# file.close()


# #3

# file=open("./subject.txt","r",encoding="utf-8")
# print(file.readline(),end="")
# print(file.readline(),end="")
# file.close()


# #4

# file=open("./colors.txt","r",encoding="utf-8")
# print(file.readlines())
# file.close()


# #5

# file=open("./student.txt","a",encoding="utf-8")
# file.write("Priya\n")
# file.close()


# #6

# with open("notes.txt", "r",encoding="utf-8") as file:
#     lines = file.readlines()

# print("Total lines:", len(lines))


# #7

# with open("story.txt","r",encoding="utf-8") as file:
#     word=file.read()
# words=word.split()
# print("total words:",len(words))    


# #8

# with open("mark.txt", "r", encoding="utf-8") as file:
#     total = 0
#     count = 0

#     for line in file:
#         if line.strip() != "":
#             marks = int(line)
#             total += marks
#             count += 1

#     if count == 0:
#         print("No marks available")
#     else:
#         average = total / count
#         print("Total:", total)
#         print("Average:", average)


# #9

# with open("source.txt", "r", encoding="utf-8") as file:
#     data = file.read()

# with open("destination.txt", "w", encoding="utf-8") as file:
#     file.write(data)


# #10

# with open("../24.File Handling/data/marks.txt", "r", encoding="utf-8") as file:
#     data = file.read()

# print(data)


# #11


# with open("numbers.txt", "r") as file:
#     data = file.readlines()

# even = open("even.txt", "w")
# odd = open("odd.txt", "w")

# for num in data:
#     num = int(num)

#     if num % 2 == 0:
#         even.write(str(num) + "\n")
#     else:
#         odd.write(str(num) + "\n")

# even.close()
# odd.close()



# #12

# with open("raw.txt", "r", encoding="utf-8") as file:
#     with open("clean.txt", "w", encoding="utf-8") as new_file:

#         for line in file:
#             if line.strip() != "":
#                 new_file.write(line)



# #13


# search_word = "python"
# count = 0

# with open("messag.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         words = line.lower().split()

#         for word in words:
#             if word == search_word:
#                 count += 1

# print("Occurrences:", count)



#14


# with open("markss.txt", "r") as file:
#     data = file.readlines()

# result = open("result.txt", "w")

# for line in data:
#     if line.strip() == "":
#         continue

#     name, marks = line.split()
#     marks = int(marks)

#     if marks >= 40:
#         result.write(name + " Pass\n")
#     else:
#         result.write(name + " Fail\n")

# result.close()



#15


# message = "Day 2: Learned file handling"

# with open("diary.txt", "a") as file:
#     pass

# with open("diary.txt", "r") as file:
#     data = file.read()

# if data != "" and not data.endswith("\n"):
#     message = "\n" + message

# with open("diary.txt", "a") as file:
#     file.write(message)

