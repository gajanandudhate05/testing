
def bubble_sort_students(students, order="asc"):

    n = len(students)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):

        swapped = False

        for j in range(n - i - 1):

            comparisons += 1

            if order == "asc":
                condition = students[j]["marks"] > students[j + 1]["marks"]
            else:
                condition = students[j]["marks"] < students[j + 1]["marks"]

            if condition:
                students[j], students[j + 1] = students[j + 1], students[j]
                swaps += 1
                swapped = True

        print("Pass", i + 1, ":", students)

        if not swapped:
            print("Array is already sorted!")
            break

    print("\nTotal comparisons:", comparisons)
    print("Total swaps:", swaps)

    return students


students = [
    {"name": "Raj", "marks": 78},
    {"name": "Amit", "marks": 45},
    {"name": "Sneha", "marks": 92},
    {"name": "Priya", "marks": 65},
    {"name": "Rahul", "marks": 88},
    {"name": "Neha", "marks": 32}
]

result = bubble_sort_students(students, "asc")

print("\nFinal sorted student records:")

for student in result:
    print(student["name"], student["marks"])
