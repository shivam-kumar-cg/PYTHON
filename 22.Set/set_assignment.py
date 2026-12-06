#1

set1={4,2,4,7}
print(set1)


#2

set1={4,2,4,7}
print(4 in set1)


#3

set1={2,4,6}
set1.update([8])
print(set1)


#4

set1={10,20,30,40}
set1.remove(20)
print(set1)


#5

color={"red","green","yellow","red"}
print(len(color))


#6

set1={1,2,3}
set2={4,5,6}
print(set1.union(set2))


#7

set1={1,2,3,4}
set2={3,4,5,6}
print(set1.intersection(set2))


#8

set1={1,2,3,4}
set2={3,4,5,6}
print(set1-set2)


#9

set1={1,2,3,4}
set2={3,4,5,6}
print(set1.symmetric_difference(set2))


#10

set1={10,20,30,40,50}
set1.difference_update([20,25])
print(set1)


#11

set1={101,102,103,104,105}
set2={103,104,105,106}
print(set1.intersection(set2))


#12

set1={1,2,3,4}
set2={3,4,5,6}
print(set1-set2)
print(set2-set1)


#13

participant1={"Asha","Ben","Dev"}
participant2={"Ben","Cara","Dev","Eli"}
print(participant1.union(participant2))


#14

required_skill={"Python","SQL","Git"}
candidate_skill={"Python","Git","HTML"}
print(required_skill-candidate_skill)


#15

set1={1,2,3,4,5}
set2={3,5,6,7}
set3={3,6,7}
result=(set1 & set2) | (set2 & set3) | (set1 & set3)
result1=result-(set1&set2&set3)
print(result1)