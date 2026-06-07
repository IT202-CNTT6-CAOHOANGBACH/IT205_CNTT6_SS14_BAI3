"""
Phân tích và thiết kế giải pháp
Input / Output
    - display_students(students): input: Danh sách học viên (list) - output: Không trả về, chỉ in ra
    - add_student(students): input: Danh sách học viên - output: Không trả về, chỉ thêm vào list
    - validate_score(score_input): input: Chuỗi nhập điểm - output: Trả về float hợp lệ hoặc None
    - find_student_by_id(students, student_id): input: Danh sách học viên, mã HV - output: Trả về index hoặc None
    - update_score(students): input: Danh sách học viên - output: Không trả về, chỉ cập nhật
    - get_rank(average_score): input: Điểm trung bình (float) - output: Chuỗi xếp loại
    - evaluate_students(students): input: Danh sách học viên - output: Không trả về, chỉ in ra
    - display_menu(): input: không có - output: In menu
    - main: hàm chính chạy chương trình

    - Lý do phải tách hàm:
        + Dễ bảo trì: Mỗi chức năng nằm trong một hàm riêng, dễ sửa lỗi.
        + Tái sử dụng: Hàm phụ trợ như validate_score, find_student_by_id có thể dùng lại nhiều nơi.
        + Đọc hiểu dễ dàng: Code ngắn gọn, rõ ràng, không bị “spaghetti code”.
"""

# triển khai code
def menu():
    print(""" 
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
    """)

def display_students(students):
    if len(students) == 0:
        print("Danh sách chưa có dữ liệu!")
    else:
        print("--- Danh sách học viên ---")
        for index, value in enumerate(students, start= 1):
            print(f"{index}. Mã: {value.get("student_id"):<7} | Tên: {value.get("name"):<15} | Toán: {value.get("math_score"):<5} | Anh: {value.get("english_score")}")

def validate_score(score_input):
    if not score_input.isdigit():
        print("Điểm không hợp lệ!")
        return None
    else:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        else:
            print("Điểm không hợp lệ, phải từ 0 đến 10")
            return None


def add_student(students):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if len(student_id) == 0:
            print("Mã học viên không được bỏ trống!")
        else:
            break
    while True:
        student_name = input("Nhập tên học viên: ") .strip()
        if len(student_name) == 0:
            print("Tên học viên không được bỏ trống!")
        else:
            break
    
    math_score = None
    while math_score is None:
        math_score = validate_score(input("Nhập điểm Toán: "))

    english_score = None
    while english_score is None:
        english_score = validate_score(input("Nhập điểm Anh: "))

    students.append({
        "student_id": student_id,
        "name": student_name,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")
    
def find_student_by_id(students, student_id):
    for idx, st in enumerate(students):
        if st["student_id"] == student_id:
            return idx
    return None

def update_score (students):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    idx = find_student_by_id(students, student_id)
    if idx is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    math_score = None
    while math_score is None:
        math_score = validate_score(input("Nhập điểm Toán mới: "))

    english_score = None
    while english_score is None:
        english_score = validate_score(input("Nhập điểm Anh mới: "))

    students[idx]["math_score"] = math_score
    students[idx]["english_score"] = english_score
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(students):
    if len(students) == 0:
        print("Danh sách học viên hiện đang trống.")
        return
    for st in students:
        avg = (st["math_score"] + st["english_score"]) / 2
        rank = get_rank(avg)
        print(f"Mã: {st['student_id']:<7} | Tên: {st['name']:<15} | ĐTB: {avg:.2f} | Xếp loại: {rank}")

def main ():
    students = [
        {
            "student_id": "RA001",
            "name": "Nguyễn Văn A",
            "math_score": 8.5,
            "english_score": 7.0
        },
        {
            "student_id": "RA002",
            "name": "Trần Thị B",
            "math_score": 9.0,
            "english_score": 9.5
        }
    ]
    while True:
        # in menu
        menu()
        choice = input("Nhập lựa chọn: ")
        
        match choice:
            case "1":
                display_students(students)
            case "2":
                add_student(students)
            case "3":
                update_score(students)
            case "4":
                evaluate_students(students)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!...")
                break
            case _:
                print("Lựa chọn không hợp lệ!...")

main()