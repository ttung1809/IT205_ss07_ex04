# ==========================================
# HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA DỮ LIỆU HR
# ==========================================

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


def normalize_phone(phone):
    """
    Chuẩn hóa số điện thoại:
    - Xóa khoảng trắng hai đầu
    - Xóa dấu -
    - Nếu toàn số thì che 6 số đầu
    - Nếu có ký tự không phải số thì trả về Invalid Format
    """
    phone = phone.strip().replace("-", "")

    if phone.isdigit():
        return "******" + phone[-4:]

    return "Invalid Format"


def normalize_employees(data):
    """
    Tách và chuẩn hóa toàn bộ dữ liệu nhân viên.
    Trả về danh sách nhân viên đã chuẩn hóa.
    """
    employees = []

    # Tách từng nhân viên theo dấu |
    employee_records = data.strip().split("|")

    for record in employee_records:
        # Tách từng trường thông tin theo dấu ;
        fields = record.split(";")

        # Nếu dữ liệu không đủ 4 trường thì bỏ qua
        if len(fields) != 4:
            continue

        employee_id = fields[0].strip().upper()
        employee_name = fields[1].strip().title()
        employee_phone = normalize_phone(fields[2])
        department = fields[3].strip().upper()

        employees.append({
            "id": employee_id,
            "name": employee_name,
            "phone": employee_phone,
            "department": department
        })

    return employees


def print_report(employees):
    """
    In báo cáo nhân viên dạng bảng.
    """
    print("\n===== BÁO CÁO NHÂN SỰ ĐÃ CHUẨN HÓA =====")
    print(f"{'ID':<10} {'Họ tên':<20} {'Số điện thoại':<18} {'Phòng ban':<10}")
    print("-" * 60)

    for employee in employees:
        print(
            f"{employee['id']:<10} "
            f"{employee['name']:<20} "
            f"{employee['phone']:<18} "
            f"{employee['department']:<10}"
        )


def search_employee(employees, search_id):
    """
    Tìm kiếm nhân viên theo ID đã chuẩn hóa.
    """
    search_id = search_id.strip().upper()

    for employee in employees:
        if employee["id"] == search_id:
            return employee

    return None


# Menu chính
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    # Chức năng 1
    if choice == "1":
        print("\nDữ liệu gốc:")
        print(raw_data)

    # Chức năng 2
    elif choice == "2":
        employees = normalize_employees(raw_data)
        print_report(employees)

    # Chức năng 3
    elif choice == "3":
        employees = normalize_employees(raw_data)

        search_id = input("Nhập mã nhân viên cần tìm: ")
        found_employee = search_employee(employees, search_id)

        if found_employee is None:
            print("Không tìm thấy nhân viên")
        else:
            print("\n===== THÔNG TIN NHÂN VIÊN =====")
            print("ID:", found_employee["id"])
            print("Họ tên:", found_employee["name"])
            print("Số điện thoại:", found_employee["phone"])
            print("Phòng ban:", found_employee["department"])

    # Chức năng 4
    elif choice == "4":
        print("Thoát chương trình")
        break

    # Edge case: nhập sai menu hoặc nhập chữ cái
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")