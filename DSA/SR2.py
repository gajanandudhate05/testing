import grades

marks = []
for i in range(1, 4):
  m = float(input(f"Enter marks for subject {i} (out of 100): "))
  marks.append(m)

pct = grades.calculate_percentage(marks)
grade = grades.get_grade(pct)

print(f"\nPercentage: {pct:.2f}%")
print(f"Grade: {grade}")