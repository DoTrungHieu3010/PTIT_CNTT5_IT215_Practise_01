def validate_student_id(student_id):
    if student_id.strip() == "":
        return "Mã sinh viên không được để trống"
    return None


def validate_name(name):
    if name.strip() == "":
        return "Tên không được để trống"
    return None


def validate_email(email):
    if "." not in email or "@" not in email:
        return "Email không đúng định dạng"
    elif email.strip() == "":
        return "EMail không được để trống"
    return None


def validate_age(age):
    if age < 16 or age > 100:
        return "Tuổi phải từ 16 đến 100"
    return None

# Test Case 1: SV01, Nguyễn Văn A, a@gmail.com, 18 thông báo thêm thành công
# Test Case 2: Mã = "" báo lỗi mã sinh viên không được để trống
# Test Case 3: Tên = ""  báo lỗi tên sinh viên không được để trống
# Test Case 4: Email = "a@gmail" báo lỗi email không hợp lệ
# Test Case 5: Tuổi = 1.6 báo lỗi tuổi phải là số nguyên