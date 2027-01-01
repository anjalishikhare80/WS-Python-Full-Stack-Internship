
# 1. Student Marks Management (List + Dictionary)
students = [
    {"id": 101, "name": "Rahul", "marks": 85},
    {"id": 102, "name": "Priya", "marks": 92},
    {"id": 103, "name": "Amit", "marks": 76},
    {"id": 104, "name": "Sneha", "marks": 89},
    {"id": 105, "name": "Karan", "marks": 67},
    {"id": 106, "name": "Pooja", "marks": 95},
    {"id": 107, "name": "Rohit", "marks": 72}
]

totalMarks = 0

for student in students:
    print(student["id"], student["name"], student["marks"])
    totalMarks += student["marks"]

averageMarks = totalMarks / len(students)

print("Total Marks", totalMarks)
print("Average Marks", averageMarks)


# 2. Remove Duplicate Student Names (List + Set)
student_names = [
    "Rahul", "Priya", "Amit", "Sneha",
    "Rahul", "Karan", "Priya", "Pooja",
    "Amit", "Rohit", "Sneha", "Karan"
]

uniqueNames = set(student_names)

print("Student Names", student_names)
print("Unique Student Names", uniqueNames)


# 3. Product Inventory (Dictionary + List)
products = {
    101: {"name": "Laptop", "price": 55000, "quantity": 10},
    102: {"name": "Mouse", "price": 500, "quantity": 50},
    103: {"name": "Keyboard", "price": 1200, "quantity": 30},
    104: {"name": "Monitor", "price": 12000, "quantity": 15},
    105: {"name": "Printer", "price": 8500, "quantity": 8},
    106: {"name": "Headphones", "price": 2000, "quantity": 25}
}

productNames = []

totalInventoryValue = 0

for id, details in products.items():
    productNames.append(details["name"])
    totalInventoryValue += details["price"] * details["quantity"]

print("Product Names", productNames)
print("Total Inventory Value", totalInventoryValue)


# 4. Employee Records (List + Dictionary)
employees = [
    {"id": 1, "name": "Amit", "department": "IT", "salary": 45000},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 38000},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 55000},
    {"id": 4, "name": "Sneha", "department": "Finance", "salary": 48000},
    {"id": 5, "name": "Karan", "department": "Sales", "salary": 35000},
    {"id": 6, "name": "Pooja", "department": "IT", "salary": 60000},
    {"id": 7, "name": "Rohit", "department": "HR", "salary": 42000}
]

itEmployees = []

for employee in employees:
    if employee["department"] == "IT":
        itEmployees.append(employee["name"])

print("IT Department Employees", itEmployees)


# 5. Contact Book (Dictionary)
contacts = {
    "Rahul": "9876543210",
    "Priya": "9876543211",
    "Amit": "9876543212",
    "Sneha": "9876543213",
    "Karan": "9876543214",
    "Pooja": "9876543215",
    "Rohit": "9876543216"
}

print("Contact Book", contacts)

print("Priya's Number", contacts["Priya"])

contacts["Anjali"] = "9876543217"
print("After Adding Contact", contacts)

contacts["Rahul"] = "9999999999"
print("After Updating Contact", contacts)

del contacts["Amit"]
print("After Deleting Contact", contacts)


# 6. Course Enrollment System (Set + Dictionary)
courses = {
    "Python": {"Rahul", "Priya", "Amit", "Sneha"},
    "Java": {"Priya", "Karan", "Pooja"},
    "MERN": {"Rahul", "Amit", "Rohit"},
    "Data Science": {"Sneha", "Pooja", "Rohit"},
    "DevOps": {"Karan", "Rahul", "Pooja"}
}

allStudents = set()

for course, students in courses.items():
    allStudents = allStudents.union(students)

print("All Enrolled Students", allStudents)

print("Python Students", courses["Python"])

commonStudents = courses["Python"] & courses["Java"]

print("Students Enrolled in Python and Java", commonStudents)


# 7. Shopping Cart (List + Dictionary)
shopping_cart = [
    {"product": "Laptop", "price": 55000, "quantity": 1},
    {"product": "Mouse", "price": 500, "quantity": 2},
    {"product": "Keyboard", "price": 1200, "quantity": 1},
    {"product": "Headphones", "price": 2000, "quantity": 2},
    {"product": "USB Drive", "price": 600, "quantity": 3}
]

totalAmount = 0

for item in shopping_cart:
    amount = item["price"] * item["quantity"]
    totalAmount += amount

    print(item["product"], ":", amount)

print("Total Shopping Cart Amount", totalAmount)


# 8. Word Frequency Counter (Dictionary)
sentence = """python is easy to learnpython is powerfulprogramming is interestingpython programming is funlearning python is easy"""

words = sentence.split()

wordFrequency = {}

for word in words:
    if word in wordFrequency:
        wordFrequency[word] += 1
    else:
        wordFrequency[word] = 1

print("Word Frequency", wordFrequency)


# 9. Find Common Subjects Among Students (Set)
student_subjects = {
    "Rahul": {"Python", "Java", "Database", "HTML"},
    "Priya": {"Python", "JavaScript", "Database", "CSS"},
    "Amit": {"Python", "Java", "HTML", "CSS"},
    "Sneha": {"Python", "Database", "JavaScript"},
    "Karan": {"Java", "Database", "HTML"},
    "Pooja": {"Python", "JavaScript", "CSS"}
}

commonSubjects = set.intersection(*student_subjects.values())

print("Common Subjects Among All Students", commonSubjects)


# 10. Student Ranking System (List + Dictionary)
students = [
    {"name": "Rahul", "marks": 78},
    {"name": "Priya", "marks": 95},
    {"name": "Amit", "marks": 85},
    {"name": "Sneha", "marks": 91},
    {"name": "Karan", "marks": 67},
    {"name": "Pooja", "marks": 98},
    {"name": "Rohit", "marks": 82},
    {"name": "Neha", "marks": 88}
]

sortedStudents = sorted(students, key=lambda student: student["marks"], reverse=True)

rank = 1

for student in sortedStudents:
    print("Rank", rank, student["name"], student["marks"])
    rank += 1
