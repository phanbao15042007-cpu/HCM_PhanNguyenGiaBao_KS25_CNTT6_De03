def menu():
    print("\n" + "=" * 50)
    print("Quản Lí Thông Tin Khách Hàng")
    print("=" * 50)
    print("1. Hiển thị danh sách khách hàng")
    print("2. Đăng ký khách hàng mới")
    print("3. Cập nhật thông tin giao dịch")
    print("4. Xóa dữ liệu khách hàng")
    print("5. Tìm kiếm khách hàng")
    print("6. Thống kê phân hạng thành viên")
    print("7. Phân hạng khách hàng tự động")
    print("8. Thoát chương trình!")
    print("=" * 50)


def validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt)

        if not user_input:
            print("Dữ liệu không được để trống, nhập lại!")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, nhập lại!")
                continue
        return user_input


def classify_customer(total_pay):
    if total_pay < 5000000:
        return "Đồng"
    elif total_pay < 15000000:
        return "Bạc"
    elif total_pay < 30000000:
        return "Vàng"
    else:
        return "Kim Cương"


def display_customers(customers):
    if not customers:
        print("Danh sách khách hàng rỗng!")
        return

    print("\n===== DANH SÁCH KHÁCH HÀNG =====")

    print(
        f"{'Mã KH':<10} | {'Họ và tên':<20} | {'SĐT':<15} | {'Tổng chi tiêu':<15} | {'Số lần mua':<12} | {'Chiết khấu':<10} | {'Hạng thành viên':<15}")

    for customer in customers:
        print(
            f"{customer.get('id').upper():<10} | {customer.get('name'):<20} | {customer.get('tel'):<15} | {customer.get('total_pay'):<15} | {customer.get('amount_buy'):<12} | {customer.get('percentent'):<10} | {customer.get('rank'):<15}")

def register_newCustomer(customers):
    while True:
        id_customer = validate_input("Nhập mã khách hàng: ")

        for customer in customers:
            if id_customer.lower() == customer.get("id").lower():
                print("Mã khách hàng trùng lặp, nhập lại!")
                break
        else:
            name_customer = validate_input("Nhập tên khách hàng: ")
            tel_customer = validate_input("Nhập số điện thoại: ")
            total_pay = validate_input("Nhập tổng chi tiêu: ", "int")
            amount_buy = validate_input("Nhập số lần mua: ", "int")
            percentent = validate_input("Nhập tỷ lệ chiết khấu (%): ", "int")

            new_customer = {
                "id": id_customer,
                "name": name_customer,
                "tel": tel_customer,
                "total_pay": total_pay,
                "amount_buy": amount_buy,
                "percentent": percentent,
                "rank": classify_customer(total_pay)
            }

            customers.append(new_customer)
            print("Đăng ký khách hàng thành công!")
            break

def main():
    customers = [
        {
            "id": "KH001",
            "name": "Tran Minh Cuong",
            "tel": "0987654321",
            "total_pay": 12500000,
            "amount_buy": 5,
            "percentent": 5,
            "rank": classify_customer(3000000)
        },
    ]

    while True:
        menu()

        choice = input(
            "Nhập vào lựa chọn của bạn (1-8): "
        )

        match choice:

            case "1":
                display_customers(customers)
            case "2":
                register_newCustomer(customers)
            case "3":
                ()
            case "4":
                ()
            case "5":
                ()
            case "6":
                ()
            case "7":
                ()
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()