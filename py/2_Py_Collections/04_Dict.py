# dictionary
# keys(), values(), items()
# get(), update(), pop()

students = {
    "name" : "Rahul",
    "age" : 22,
    "course" : "Python",
    "marks" : 85
}
print(students["name"])

# update
students["marks"] = 90

# add 
print("=+++++++++++++")
students["address"] = {
    "city": "Pune",
    "state": "MH",
    "pincode":"411000"

}
print("Address new city ",students)
# loop
print("loop output")
for key, value in students.items():
    if isinstance(value, dict):
        for k, v in value.items():
            print(k, "------", v)
    else:
        print(key, "------", value)

    


print("The data type is",type(students)) 

a = 10
b = "Random"
c = {"price" : 1000}

print(isinstance(a, int))
print(isinstance(b, str))
print(isinstance(c, dict))




a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))


# questions

# 1. Remove duplicates from a list using a set.
numList = [60, 10, 90, 40, 70, 50, 10, 60, 40]
print(numList)
uniqueNumSet = set(numList)
uniqueNumList = list(uniqueNumSet)

print("unique num list",uniqueNumList)

# 2. Find common elements in two lists.
list1 = [50, 10, 60, 60, 40]
list2 = [60, 10, 90, 40, 70]
commonElemt = set(list1) & set(list2)
print("common element", commonElemt)

# 3. Find unique elements in two lists.
uniqueElemt = set(list1) ^ set(list2)
print("unique element are ", uniqueElemt)

# 4. Find elements present in the first list but not the second.
presentInFirstSet = set(list1) - set(list2)
print("The element present in first set but not in secong set are",presentInFirstSet )

# 5. Check whether one set is a subset of another.
l1 = {1, 2, 3}
l2 = {1, 2, 3, 4,5, 6}
if l1.issubset(l2):
    print(l1, "is subset of", l2)
else:
    print(l1, "is not subset of", l2)

# 6. Find students enrolled in either of two courses.
python_batch = {"Rahul" , "Pooja"}
java_batch = {"Ritesh", "Rahul", "Anjali"}

# allStudents = python_batch | java_batch

allStudents = python_batch.union(java_batch)

print("Students present in either of batch are", allStudents)

# 7. Find students enrolled in both courses.
# inBothCourse = python_batch.intersection(java_batch)
inBothCourse = python_batch & java_batch

print("Students present in both courses are", inBothCourse)



# 8. Find unique characters in a string.
word = "programming"
uniqueChar = set(word)
print(uniqueChar)

# 9. Check whether two strings contain the same unique characters.
word1 = "programming"
if set(word) == set(word1):
    print("Same Word")

else:
    print("Diffrent word")


# union | 
# intersection & --- comman  
# diffrence - 



a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))


# questions

# 1. Remove duplicates from a list using a set.
numList = [60, 10, 90, 40, 70, 50, 10, 60, 40]
print(numList)
uniqueNumSet = set(numList)
uniqueNumList = list(uniqueNumSet)

print("unique num list",uniqueNumList)

# 2. Find common elements in two lists.
list1 = [50, 10, 60, 60, 40]
list2 = [60, 10, 90, 40, 70]
commonElemt = set(list1) & set(list2)
print("common element", commonElemt)

# 3. Find unique elements in two lists.
uniqueElemt = set(list1) ^ set(list2)
print("unique element are ", uniqueElemt)

# 4. Find elements present in the first list but not the second.
presentInFirstSet = set(list1) - set(list2)
print("The element present in first set but not in secong set are",presentInFirstSet )

# 5. Check whether one set is a subset of another.
l1 = {1, 2, 3}
l2 = {1, 2, 3, 4,5, 6}
if l1.issubset(l2):
    print(l1, "is subset of", l2)
else:
    print(l1, "is not subset of", l2)

# 6. Find students enrolled in either of two courses.
python_batch = {"Rahul" , "Pooja"}
java_batch = {"Ritesh", "Rahul", "Anjali"}

# allStudents = python_batch | java_batch

allStudents = python_batch.union(java_batch)

print("Students present in either of batch are", allStudents)

# 7. Find students enrolled in both courses.
# inBothCourse = python_batch.intersection(java_batch)
inBothCourse = python_batch & java_batch

print("Students present in both courses are", inBothCourse)



# 8. Find unique characters in a string.
word = "programming"
uniqueChar = set(word)
print(uniqueChar)

# 9. Check whether two strings contain the same unique characters.
word1 = "programming"
if set(word) == set(word1):
    print("Same Word")

else:
    print("Diffrent word")


# union | 
# intersection & --- comman  
# diffrence - 




# questions

# 1. Create a student record using a dictionary.
student = {
    "name": "Anjali",
    "roll_no": 101,
    "course": "Python",
    "marks": 85
}

print("Student Record", student)


# 2. Find the student with the highest marks.
students = {
    "Rahul": 78,
    "Pooja": 92,
    "Anjali": 85,
    "Ritesh": 88
}

highestMarks = max(students.values())

for name, marks in students.items():
    if marks == highestMarks:
        print("Student with highest marks is", name)
        print("Highest marks are", marks)


# 3. Calculate the average marks of students.
marks = {
    "Rahul": 78,
    "Pooja": 92,
    "Anjali": 85,
    "Ritesh": 88
}

totalMarks = sum(marks.values())
totalStudents = len(marks)

averageMarks = totalMarks / totalStudents

print("Total Marks", totalMarks)
print("Average Marks", averageMarks)


# 4. Count the frequency of words in a sentence.
sentence = "python is easy and python is powerful"

words = sentence.split()
wordFrequency = {}

for word in words:
    if word in wordFrequency:
        wordFrequency[word] += 1
    else:
        wordFrequency[word] = 1

print("Word Frequency", wordFrequency)


# 5. Count the frequency of characters in a string.
word = "programming"

charFrequency = {}

for char in word:
    if char in charFrequency:
        charFrequency[char] += 1
    else:
        charFrequency[char] = 1

print("Character Frequency", charFrequency)


# 6. Merge two dictionaries.
dict1 = {
    "name": "Anjali",
    "age": 21
}

dict2 = {
    "course": "Python",
    "marks": 85
}

mergedDict = dict1 | dict2

print("Merged Dictionary", mergedDict)


# 7. Find common keys between two dictionaries.
dict1 = {
    "name": "Anjali",
    "age": 21,
    "course": "Python"
}

dict2 = {
    "name": "Rahul",
    "age": 22,
    "city": "Pune"
}

commonKeys = dict1.keys() & dict2.keys()

print("Common Keys", commonKeys)


# 8. Sort a dictionary by values.
marks = {
    "Rahul": 78,
    "Pooja": 92,
    "Anjali": 85,
    "Ritesh": 88
}

sortedMarks = dict(sorted(marks.items(), key=lambda item: item[1]))

print("Dictionary Sorted By Values", sortedMarks)


# 9. Create a phone book application.
phoneBook = {
    "Rahul": 9876543210,
    "Pooja": 9876543211,
    "Anjali": 9876543212
}

print("Phone Book", phoneBook)

phoneBook["Ritesh"] = 9876543213
print("After Adding Contact", phoneBook)

print("Anjali's Number", phoneBook["Anjali"])

phoneBook["Pooja"] = 9999999999
print("After Updating Contact", phoneBook)

del phoneBook["Rahul"]
print("After Deleting Contact", phoneBook)


# 10. Create a product inventory system.
inventory = {
    "Laptop": 5,
    "Mobile": 10,
    "Keyboard": 15,
    "Mouse": 20
}

print("Product Inventory", inventory)

inventory["Laptop"] += 3
print("After Adding Stock", inventory)

inventory["Mobile"] -= 2
print("After Selling Products", inventory)

print("Available Products")

for product, quantity in inventory.items():
    print(product, ":", quantity)


# 11. Store multiple student records using a list of dictionaries.
students = [
    {"name": "Rahul", "age": 21, "marks": 78},
    {"name": "Pooja", "age": 22, "marks": 92},
    {"name": "Anjali", "age": 21, "marks": 85},
    {"name": "Ritesh", "age": 22, "marks": 88}
]

for student in students:
    print(student)


# 12. Group students based on their courses.
students = [
    {"name": "Rahul", "course": "Python"},
    {"name": "Pooja", "course": "Java"},
    {"name": "Anjali", "course": "Python"},
    {"name": "Ritesh", "course": "Java"},
    {"name": "Sneha", "course": "Python"}
]

courseGroups = {}

for student in students:
    course = student["course"]
    name = student["name"]

    if course in courseGroups:
        courseGroups[course].append(name)
    else:
        courseGroups[course] = [name]

print("Students Grouped By Courses", courseGroups)
