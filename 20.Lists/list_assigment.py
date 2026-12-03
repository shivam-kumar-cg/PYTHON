# #1

# num=[10,20,30,40,50,60,70,80,90,100]
# print(num[0])
# print(num[len(num)-1])


# #2

# color=["Red","Green","Yellow","Blue","Purple"]
# print(color[2])


# #3

# food=["Pizza","Burger","cake","Momos","Pasta"]
# print(food[-2])


# #4

# score=[88,97,90,100,38,78,86]
# score[3]=100
# print(score)


# #5

# score=[88,97,90,100,38,78,86]
# print(score[:3])


# #6

# letter=["a","b","c","d","e","f","g"]
# print(letter[2:])


# #7

# num=[2,4,6,8,10,12,14,16]
# print(num[::2])


# #8

# python=["p","y","t","o","n"]
# print(python[::-1])


# #9

# num=[5,10,15,20,25,30,35,40,45,50]
# num.append(55)
# print(num)


# #10

# num=[5,10,15,20,25,30,35,40,45,50]
# num.extend([55,60])
# print(num)


# #11

# num=[5,10,15,20,25,30,35,15,40,45,50,30,25,15,15,]
# print(num.count(15))


# #12

# num=[5,10,15,20,25,30,35,15,40,45,50,30,25,15,15,]
# num.sort()
# print(num)


#13

matrix=[
     [1,2,3],
     [4,5,6],
     [7,8,9]
]     

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if i==1:
            print(matrix[i][j],end=" ")
        if j==1:
            print(matrix[i][j],end=" ")    