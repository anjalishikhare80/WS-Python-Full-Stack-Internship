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




# 1. Create a student record using a dictionary.


# 2. Find the student with the highest marks.
# 3. Calculate the average marks of students.
# 4. Count the frequency of words in a sentence.
# 5. Count the frequency of characters in a string.
# 6. Merge two dictionaries.
# 7. Find common keys between two dictionaries.
# 8. Sort a dictionary by values.
# 9. Create a phone book application.
# 10. Create a product inventory system.
# 11. Store multiple student records using a list of dictionaries.
# 12. Group students based on their courses.
