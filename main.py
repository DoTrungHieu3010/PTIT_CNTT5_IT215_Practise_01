from student_service import *

while True:
    print("======QUẢN LÝ SINH VIÊN======")
    print("1. Thêm sinh viên")
    print("2. Hiển thị danh sách")
    print("3. Tìm sinh viên theo mã")
    print("4. Lọc sinh viên theo tuổi")
    print("5. Thoát")
    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            student_id = input("Nhập mã sinh viên: ")
            name = input("Nhập tên sinh viên: ")
            email = input("Nhập email: ")
            try:
                age = int(input("Nhập tuổi: "))
                add_student(student_id, name, email, age)
            except ValueError:
                print("Tuổi phải là số nguyên")

        case "2":
            display_students()

        case "3":
            student_id = input("Nhập mã sinh viên cần tìm: ")
            find_student(student_id)

        case "4":
            try:
                age = int(input("Nhập tuổi cần lọc: "))
                filter_by_age(age)
            except ValueError:
                print("Tuổi phải là số nguyên")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")