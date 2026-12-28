def calculate_percentage(marks):
    if not marks:
        return 0
    return sum(marks)/len(marks)

def get_grade(percentage):
    if percentage >=75:
        return "A"
    elif percentage >=60:
        return "B"
    elif percentage >=40:
        return "c"
    else:
        return"fail"