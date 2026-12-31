student = ("Rahul", 22 , "Python")
print(type(student))

# destructure
name, age, course = student
print(name)
print(age)
print(course)

# find the maximum and minimum tuple elements

numbers = (60, 10, 90, 40, 70, 50, 20, 30, 80)

maxNum = max(numbers)
print("Maximum number is ",maxNum)

minNum = min(numbers)
print("Minimum number is ", minNum)


# Count occurance of element
ele = 40
occurence40 = numbers.count(40)
print("Occurance of 40 is ", occurence40)

# find the index of a given element
element = 50
for v in numbers:
    index50 = numbers.index(element)
    break
print("index of 50 is ", index50)


# convert the tuple into a list and update an element
list_num = list(numbers)
list_num[3] = 100

numbers = tuple(list_num)
print(numbers)

# find the common elemnt between two tuples
num1 = (1, 2, 3, 4, 5)
num2 = (2, 3, 6, 7, 8, 9)

commonElmt = []
for num in num1:
    if(num in num2):
        commonElmt.append(num)
        

print(commonElmt)
tupleOfCommonEle = tuple(commonElmt)
print(tupleOfCommonEle)

# concatenate two tuples
concatNum = num1 + num2
print(concatNum)

# remove duplicate values by converting through a set

uniqueNum = set(numbers)
print(uniqueNum)

# find the sum of numeric tuple ele

sumNum = 0
for num in numbers:
    sumNum += num
print("Sum is :",sumNum)
