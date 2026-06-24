class CourseRegistration:
    def __init__(self, id, student_name, course_name,tuition_fee, discount, extra_fee):
        self.id = id 
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee 
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee = 0.0
        self.fee_style = ""

    def calculate_total_fee(self):
        self.calculate_total_fee = (self.tuition_fee - self.discount) + self.extra_fee
        return self.total_fee
    
    def classify_fee(self):
        if self.total_fee < 3000000:
            self.classify_fee = "Thấp"
        elif self.total_fee < 7000000:
            self.classify_fee ="Trung bình"
        elif self.total_fee < 15000000:
            self.classify_fee = "Cao"
        else:
            self.classify_fee = "Rất cao"
        return self.classify_fee

class CourseRegistrationManager:
    def __init__(self):
        self.registrations:list[CourseRegistration] = []

    @staticmethod
    def validate_course(prompt :str, input_type:str = "str"):
        input_user = prompt(input_type)
        while True:
            if input_user == "":
                print("Dữ liệu không được để trống!!!")
                continue

            if input_type == "int":
                try:
                    value = int(input_user)
                    if value < 0:
                        print("Giá Trị phải lớn hơn hoặc bằng 0!!!")
                        continue
                    return value
                except:
                    print("Dữ liệu nhập Không hợp lệ!!!")
                    continue
            
            return input_user
        

    def show_all(self):
        if not self.registrations:
            print("Danh sách đang rỗng!!!")
            return
        
        print("======DANH SÁCH ĐĂNG KÝ KHÓA HỌC======")
        print(f"{'Mã đăng ký':<10} | {'Tên học viên':<15} | {'Tên khóa học':<15} | {'Học phí gốc':<10} | {'Giảm giá':<10} | {'Phụ phí':<10} | {'Tổng học phí':<10} | {'Phân loại học phí':<15}")
        for i,v in enumerate(self.registrations):
                print(f"{v.id:<10} | {v.student_name:<15} | {v.course_name:<15} | {v.tuition_fee:<10} | {v.discount:<10} | {v.extra_fee:<10} | {v.total_fee:<10} | {v.classify_fee:<15}")

    def add_registration(self):
        while True:
            input_id = self.validate_course("Nhập vào Mã khóa học muốn đăng ký: ")
            for i,v in enumerate(self.registrations):
                if input_id.upper() == v.id.upper():
                    print("Mã khóa học này đã tồn tại!!!")
                    return  
            else:
                break
        student_name = self.validate_course("Nhập vào Tên học viên: ")
        course_name = self.validate_course("Nhập vào Tên khóa học mới: ")
        tuition_fee = self.validate_course("Nhập vào học phí gốc: ", "int")
        discount = self.validate_course("Nhập vào giảm giá: ","int")
        extra_fee = self.validate_course("Nhập vào phụ phí: ","int")

        new_course = CourseRegistration(self, id, student_name, course_name,tuition_fee, discount, extra_fee)
        self.registrations.append(new_course)
        new_course.calculate_total_fee()
        new_course.classify_fee()
        print("Đã thêm thành công!!!")
    
    def delete_registration(self):
        if not self.registrations:
            print("Danh sách đang trống!!!")
            return
        
        while True:
            input_id = self.validate_course("Nhập vào Mã khóa học cần xóa: ")
            for i,v in enumerate(self.registrations):
                if input_id.upper() == v.id.upper():
                    print("Bạn có chắc chắn muốn xóa đăng ký khóa học này? (Y/N): ")
                    mini_choice = self.validate_course("")
                    if mini_choice.upper() == "Y":
                        self.registrations.pop(i)
                        print("Đã xóa thành công!!!")
                        break
                    else:
                        print("Đã hủy thao tác!!!")
                        break
                else:
                    print("Không tìm thấy Đăng ký khóa học cần xóa")
                    break
                        

def main():
    manager = CourseRegistrationManager()

    while True:
        print("""
==========MENU==========
1. Hiển thị danh sách đăng ký Khóa học
2. Thêm đăng ký khóa học mới
3. Cập nhật học phí
4. Xóa đăng ký khóa học
5. Tìm kiếm đăng ký
6. Thoát
========================
""")
        choice = input("Nhập lựa chọn của bạn (1-6): ")
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_registration()
            case "3":
                print()
            case "4":
                manager.delete_registration()
            case "5":
                print()
            case "6":
                print("Thoát chương trình!!!")
                break
            case _:
                print("Nhập vào không hợp lệ! vui lòng nhập lại")

if __name__ == "__main__":
    main()
        