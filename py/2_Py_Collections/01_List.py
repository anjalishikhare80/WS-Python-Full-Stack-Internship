print("1. Find the Largest Number in a List")

numbers = [10, 20, 50, 30, 40]
largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest number:", largest)


print("2. Find the Smallest Number in a List")

numbers = [10, 20, 50, 30, 40]
smallest = numbers[0]

for i in numbers:
    if i < smallest:
        smallest = i

print("Smallest number:", smallest)


print("3. Calculate Sum and Average of List Elements")

numbers = [10, 20, 30, 40, 50]
total = 0

for i in numbers:
    total = total + i

average = total / len(numbers)

print("Sum:", total)
print("Average:", average)


print("4. Find Even and Odd Numbers from a List")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even numbers:", even)
print("Odd numbers:", odd)


print("5. Remove Duplicate Elements")

numbers = [10, 20, 10, 30, 20, 40, 50, 30]
unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

print("Original list:", numbers)
print("List without duplicates:", unique)


print("6. Find the Second-Largest Number")

numbers = [10, 40, 20, 50, 30, 50]
unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

unique.sort()

if len(unique) >= 2:
    print("Second largest number:", unique[-2])
else:
    print("Second largest number is not available")


print("7. Reverse a List Without Using reverse()")

numbers = [10, 20, 30, 40, 50]
reversed_list = []

for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])

print("Original list:", numbers)
print("Reversed list:", reversed_list)


print("8. Sort a List Without Using sort()")

numbers = [50, 20, 40, 10, 30]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            temp = numbers[i]
            numbers[i] = numbers[j]
            numbers[j] = temp

print("Sorted list:", numbers)


print("9. Count the Frequency of Each Element")

numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}

for i in numbers:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

print("Element frequency:", frequency)


print("10. Merge Two Lists")

list1 = [10, 20, 30]
list2 = [40, 50, 60]

merged_list = list1 + list2

print("First list:", list1)
print("Second list:", list2)
print("Merged list:", merged_list)


print("11. Find Common Elements Between Two Lists")

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
common = []

for i in list1:
    if i in list2 and i not in common:
        common.append(i)

print("Common elements:", common)


print("12. Separate Positive and Negative Numbers")

numbers = [10, -5, 20, -15, 0, 30, -25]
positive = []
negative = []

for i in numbers:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)

print("Positive numbers:", positive)
print("Negative numbers:", negative)


print("13. Move All Zeros to the End")

numbers = [0, 10, 0, 20, 30, 0, 40]
result = []

for i in numbers:
    if i != 0:
        result.append(i)

for i in numbers:
    if i == 0:
        result.append(i)

print("Original list:", numbers)
print("List after moving zeros:", result)


print("14. Find Missing Numbers in a Sequence")

numbers = [1, 2, 3, 5, 7, 8, 10]
missing = []

for i in range(min(numbers), max(numbers) + 1):
    if i not in numbers:
        missing.append(i)

print("Original list:", numbers)
print("Missing numbers:", missing)


print("15. Find Pairs Whose Sum Equals a Given Target")

numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print("Pair:", numbers[i], numbers[j])


