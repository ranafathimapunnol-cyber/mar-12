student = {}
def add_student(name, age, grade):
    student[name] = {'age': age, 'grade': grade}
def get_student(name):
    return student.get(name, "Student not found")
def update_student(name, age=None, grade=None):
    if name in student:
        if age is not None:
            student[name]['age'] = age
        if grade is not None:
            student[name]['grade'] = grade
    else:
        return "Student not found"
def delete_student(name):
    if name in student:
        del student[name]
    else:
        return "Student not found"
# Example usage:
add_student("Alice", 20, "A")
add_student("Bob", 22, "B")
print(get_student("Alice"))  # Output: {'age': 20, 'grade':

update_student("Alice", grade="A+")
print(get_student("Alice"))  # Output: {'age': 20, 'grade': 'A+'}
delete_student("Bob")         
print(get_student("Bob"))    # Output: Student not found