from validators import *

students = []

def add_student(student_id, name, email, age):
    error = validate_student_id(student_id)
    if error:
        print(error)
        return

    error = validate_name(name)
    if error:
        print(error)
        return

    error = validate_email(email)
    if error:
        print(error)
        return

    error = validate_age(age)
    if error:
        print(error)
        return

    for student in students:
        if student["id"] == student_id:
            print("Mã sinh viên đã tồn tại")
            return

        if student["email"] == email:
            print("Email đã tồn tại")
            return

    students.append({
        "id": student_id,
        "name": name.strip(),
        "email": email,
        "age": age
    })
    print("Thêm sinh viên thành công")


def display_students():
    if len(students) == 0:
        print("Chưa có sinh viên")
        return

    print("=====DANH SÁCH SINH VIÊN=====")
    for student in students:
        print(f"""
Mã: {student['id']}
Tên: {student['name']}
Email: {student['email']}
Tuổi: {student['age']}""")
        

def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            print("Thông tin sinh viên:")
            print(student)
            return
    print("Không tìm thấy sinh viên")


def filter_by_age(age):
    check = False
    for student in students:
        if student["age"] >= age:
            print(student)
            check = True

    if not check:
        print("Không tìm thấy sinh viên")