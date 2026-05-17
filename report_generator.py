def calculate_average(marks):
    return sum(marks) / len(marks)

def get_grade(average):
    if average >= 80:
        return 'A'
    elif average >= 70:
        return 'B'
    elif average >= 60:
        return 'C'
    elif  average >= 50:
        return 'D'
    else:
        return 'E'
    
def make_student_report(name, backend, frontend, design):
    average = calculate_average([backend, frontend, design])
    grade = get_grade(average)
    return {
        'name': name,
        'Backend': backend,
        'Frontend': frontend,
        'Design': design,
        'average': average,
        'grade': grade
    }
name = input("Enter student name: ")
backend = int(input("Enter Backend marks: "))
frontend = int(input("Enter Frontend marks: "))
design = int(input("Enter design marks: "))


report = make_student_report(name, backend, frontend, design)
print(report)