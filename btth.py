from abc import ABC, abstractmethod


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount: float) -> None:
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount: float) -> None:
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code: str, name: str):
        self.emp_code = emp_code
        self._name = self._normalize_name(name)
        self.__working_hours = 0

    def _normalize_name(self, name: str) -> str:
        if not name:
            return ""
        return " ".join(name.strip().upper().split())

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, val: str):
        self._name = self._normalize_name(val)

    @property
    def working_hours(self) -> int:
        return self.__working_hours

    def _add_working_hours(self, hours: int):
        if hours <= 0:
            raise ValueError(
                "Số lượng cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self) -> float:
        pass

    @abstractmethod
    def update_kpi(self, progress: float):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code: str) -> bool:
        if len(emp_code) == 10 and emp_code.startswith("RKE"):
            return True
        return False

    @classmethod
    def update_base_salary_rate(cls, new_rate: float):
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code: str, name: str):
        super().__init__(emp_code, name)
        self.teaching_slots = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)

    def calculate_salary(self) -> float:
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError(
                "Số lượng cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        slots = int(progress)
        self.teaching_slots += slots
        self._add_working_hours(slots * 2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code: str, name: str):
        super().__init__(emp_code, name)
        self.revenue_generated = 0.0
        self.kpi_target = 100000000.0

    def calculate_salary(self) -> float:
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError(
                "Số lượng cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += progress
        self._add_working_hours(8)


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code: str, name: str):
        super().__init__(emp_code, name)
        if not hasattr(self, 'revenue_generated'):
            self.revenue_generated = 0.0
        if not hasattr(self, 'kpi_target'):
            self.kpi_target = 100000000.0

    def calculate_salary(self) -> float:
        base_component = self.working_hours * self.base_salary_rate
        lecturer_bonus = self.teaching_slots * 500000
        admission_bonus = self.revenue_generated * 0.05
        return base_component + lecturer_bonus + admission_bonus

    def update_kpi(self, progress: float):
        AdmissionStaff.update_kpi(self, progress)


def execute_payroll(payment_service, employee: BaseEmployee, amount: float):
    if not hasattr(payment_service, "transfer_salary"):
        raise AttributeError(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")
    payment_service.transfer_salary(employee, amount)


def main():
    employees = []
    current_employee = None

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("=====================================================")

        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")

            type_choice = input("Chọn loại nhân sự (1-3): ").strip()
            if type_choice not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ!")
                continue

            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()

            if not BaseEmployee.validate_employee_code(emp_code):
                print(
                    f"Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
                continue

            if any(e.emp_code == emp_code for e in employees):
                print("Lỗi: Mã nhân sự này đã tồn tại trên hệ thống!")
                continue

            name = input("Nhập họ và tên: ")

            try:
                if type_choice == "1":
                    new_emp = Lecturer(emp_code, name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif type_choice == "2":
                    new_emp = AdmissionStaff(emp_code, name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                else:
                    new_emp = HybridManager(emp_code, name)
                    print("Tuyển dụng Quản lý Hybrid thành công!")

                employees.append(new_emp)
                current_employee = new_emp
                print(f"Tên nhân sự: {current_employee.name}")

            except TypeError as e:
                print(f"Lỗi hệ thống: {e}")

        elif choice == "2":
            if not current_employee:
                print("Chưa chọn hoặc chưa tạo nhân sự, vui lòng tuyển dụng trước!")
                if employees:
                    current_employee = employees[0]
                    print(
                        f"-> Tự động chọn nhân sự đầu tiên làm active: {current_employee.name}")
                else:
                    continue

            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {type(current_employee).__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")

            if isinstance(current_employee, Lecturer):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if isinstance(current_employee, AdmissionStaff):
                print(
                    f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")

            print("\n--- DANH SÁCH MRO KIỂM TRA THỨ TỰ KẾ THỪA ---")
            mro_list = [cls.__name__ for cls in type(current_employee).__mro__]
            print(" -> ".join(mro_list))

        elif choice == "3":
            if not current_employee:
                print("Chưa chọn hoặc chưa tạo nhân sự đang hoạt động!")
                continue

            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")

            task_choice = input("Chọn tác vụ (1-2): ").strip()

            try:
                if task_choice == "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print(
                            "Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(
                            f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print(f"Số giờ làm việc tích lũy: +2 giờ.")
                    else:
                        print(
                            "Lỗi: Nhân viên tuyển sinh không có chức năng đứng lớp giảng dạy!")
                elif task_choice == "2":
                    if isinstance(current_employee, HybridManager) or isinstance(current_employee, AdmissionStaff):
                        val_input = float(
                            input("Nhập giá trị doanh số hợp đồng mới mang về: ").strip())
                    else:
                        val_input = float(
                            input("Nhập số ca dạy đã hoàn thành thêm để cập nhật KPI: ").strip())

                    if val_input <= 0:
                        print(
                            "Lỗi: Số lượng cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
                        continue

                    current_employee.update_kpi(val_input)
                    print("Cập nhật KPI thành công!")
                    if hasattr(current_employee, 'revenue_generated'):
                        print(
                            f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND.")
                    else:
                        print(
                            f"Số ca dạy tích lũy mới: {current_employee.teaching_slots} ca.")
                else:
                    print("Tác vụ không hợp lệ!")
            except ValueError:
                print("Lỗi: Vui lòng nhập đúng dữ liệu số định dạng hợp lệ!")

        elif choice == "4":
            if not current_employee:
                print("Chưa có dữ liệu nhân sự đang hoạt động!")
                continue

            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            print(
                f"Nhân sự: {current_employee.name} (Loại: {type(current_employee).__name__})")
            print(
                f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND")
            print(
                f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")

            base_salary_total = current_employee.working_hours * \
                current_employee.base_salary_rate
            print(f"Lương cứng theo giờ: {base_salary_total:,.0f} VND")

            allowance = 0
            if isinstance(current_employee, HybridManager):
                allowance = (current_employee.teaching_slots * 500000) + \
                    (current_employee.revenue_generated * 0.05)
                print(
                    f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {allowance:,.0f} VND")
            elif isinstance(current_employee, Lecturer):
                allowance = current_employee.teaching_slots * 500000
                print(f"Phụ cấp đứng lớp giảng dạy: {allowance:,.0f} VND")
            elif isinstance(current_employee, AdmissionStaff):
                allowance = current_employee.revenue_generated * 0.05
                print(f"Hoa hồng doanh số đạt được: {allowance:,.0f} VND")

            total_salary = current_employee.calculate_salary()
            print(f"Tổng lương thực nhận tháng này: {total_salary:,.0f} VND")

        elif choice == "5":
            if not current_employee:
                print("Vui lòng khởi tạo nhân sự hiện tại trước!")
                continue

            other_employees = [
                e for e in employees if e.emp_code != current_employee.emp_code]
            if not other_employees:
                print(
                    "Hệ thống chưa có đủ từ 2 nhân sự trở lên để thực hiện phép toán gộp và so sánh!")
                print(
                    "Vui lòng chọn chức năng 1 để tuyển dụng thêm ít nhất 1 nhân sự khác đối ứng.")
                continue

            print(f"\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(
                f"Nhân sự hiện tại (A): {current_employee.name} (Giờ công: {current_employee.working_hours} giờ)")
            print("Danh sách nhân sự đối ứng trên hệ thống:")
            for idx, emp in enumerate(other_employees):
                print(
                    f"{idx + 1}. Mã: {emp.emp_code} - Tên: {emp.name} - Giờ công: {emp.working_hours} giờ")

            try:
                target_idx = int(
                    input("Chọn nhân sự đối ứng (B) từ danh sách: ").strip()) - 1
                if target_idx < 0 or target_idx >= len(other_employees):
                    print("Lựa chọn nằm ngoài phạm vi!")
                    continue

                target_emp = other_employees[target_idx]

                is_less = current_employee < target_emp
                if is_less:
                    print(
                        f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
                else:
                    print(
                        f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A KHÔNG ÍT HƠN nhân sự B.")

                total_hours = current_employee + target_emp
                print(
                    f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")

                print(
                    "\n[Thử nghiệm Edge Case Bẫy 3]: Thử so sánh nhân sự với chuỗi văn bản lạ 'String Data'")
                try:
                    result = current_employee < "String Data"
                except TypeError:
                    print(
                        "-> Bẫy dữ liệu hoạt động chính xác! Hệ thống đã từ chối xử lý và ném lỗi loại trừ TypeError (NotImplemented).")

            except ValueError:
                print("Vui lòng nhập số thứ tự hợp lệ!")

        elif choice == "6":
            if not current_employee:
                print("Không có nhân sự nào đang active để thanh toán lương!")
                continue

            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print(
                "3. Thử nghiệm cổng thanh toán giả mạo không tích hợp (Kích hoạt Bẫy số 4)")

            bank_choice = input("Chọn cổng ngân hàng (1-3): ").strip()
            salary_amount = current_employee.calculate_salary()

            if bank_choice == "1":
                service = VietcombankCorporateService()
                execute_payroll(service, current_employee, salary_amount)
            elif bank_choice == "2":
                service = TechcombankCorporateService()
                execute_payroll(service, current_employee, salary_amount)
            elif bank_choice == "3":
                class UnregisteredFakeBankService:
                    def send_money_fake(self):
                        pass

                invalid_service = UnregisteredFakeBankService()
                print(
                    "[Hệ thống]: Thực hiện đẩy lệnh thanh toán sang cổng chưa đăng ký...")
                try:
                    execute_payroll(invalid_service,
                                    current_employee, salary_amount)
                except AttributeError as e:
                    print(f"-> [Bắt lỗi Edge Case thành công]: {e}")
            else:
                print("Lựa chọn cổng thanh toán sai!")

        elif choice == "7":
            print("\nCảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print("Chức năng chưa hợp lệ. Vui lòng chọn lại giá trị từ 1 đến 7.")


if __name__ == "__main__":
    main()
