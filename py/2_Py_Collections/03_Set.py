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



