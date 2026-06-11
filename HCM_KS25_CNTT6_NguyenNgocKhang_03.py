def validate_input(prompt : str, input_type : str = "str", error : str = "Dữ liệu"):
    while True:
        value_input = input(prompt).strip()
        if not value_input:
            print(f"{error} không được bỏ trống! nhập lại")
            continue
        
        if input_type == "int":
            try:
                value = int(value_input)
                if value < 0:
                    print(f"{error} phải lớn hơn 0! nhập lại")
                    continue
                return value

            except ValueError:
                print(f"{error} không hợp lệ! nhập lại")
                continue

        return value_input


def menu():
    print(f""" 
{'='*35}
    QUẢN LÝ KHÁCH HÀNG
{'='*35}
1. Hiển thị danh sách khách hàng
2. Đăng ký khách hàng mới
3. Cập nhật thông tin giao dịch
4. Xóa dữ liệu khách hàng
5. Tìm kiếm khách hàng
6. Thống kê phân hạng thành viên
7. Thoát chương trình
{'='*35}
    """)

def classify_discount(total_spend):
    temp_discount = 0.0
    if total_spend < 5000000:
        temp_discount = 0.0
        return temp_discount
    elif 5000000 <= total_spend < 15000000:
        temp_discount = 0.02
        return temp_discount
    elif 15000000 <= total_spend < 30000000:
        temp_discount = 0.05
        return temp_discount
    else:
        temp_discount = 0.1
        return temp_discount

def classify_rank(total_spend):
    temp_rank = ""
    if total_spend < 5000000:
        temp_rank = "Đồng"
        return temp_rank
    elif 5000000 <= total_spend < 15000000:
        temp_rank = "Bạc"
        return temp_rank
    elif 15000000 <= total_spend < 30000000:
        temp_rank = "Vàng"
        return temp_rank
    else:
        temp_rank = "Kim cương"
        return temp_rank

def display_list_customer(list_customer):
    if not list_customer:
        print("danh sách chưa có dữ liệu khách hàng!")
        return
    print("---- DANH SÁCH KHÁCH HÀNG ----")
    print(f"{'Mã khách hàng':<15} | {'Họ Tên':<25} | {'Số điện thoại':<15} | {'Tổng chi tiêu':<20} | {'Số lần mua':<15} | {'Tỷ lệ chiết khấu (%)':<20} | {'Hạng thành viên':<15}")
    for cus in list_customer:
        print(f"{cus.get('id'):<15} | {cus.get('name'):<25} | {cus.get('phone'):<15} | {cus.get('total_spend'):<20} | {cus.get('bought_count'):<15} | {(cus.get('discount') * 100):<20} | {cus.get('rank'):<15}")

def add_customer(list_customer):
    while True:
        add_id = validate_input("Nhập vào mã khách hàng mới: ", "str", "Mã khách hàng").strip().upper()
        for cus in list_customer:
            if add_id == cus.get("id"):
                print("Mã khách hàng đã tồn tại! nhập lại")
                break
        else:
            add_name = validate_input("Nhập vào họ tên khách hàng mới: ", "str", "Họ tên khách hàng").strip()
            add_phone = validate_input("Nhập vào số điện thoại khách hàng mới: ", "str", "Số điện thoại khách hàng").strip()
            add_total_spend = validate_input("Nhập vào tổng chi tiêu ban đầu: ", "int", "Tổng chi tiêu")
            add_bought_count = validate_input("Nhập vào số lần mua ban đầu: ", "int", "Số lần mua")

            new_customer = {
                "id": add_id,
                "name": add_name,
                "phone": add_phone,
                "total_spend": add_total_spend,
                "bought_count": add_bought_count,
                "discount": classify_discount(add_total_spend),
                "rank": classify_rank(add_total_spend)
            }
            list_customer.append(new_customer)
            print("Đã thêm khách hàng thành công!")
            break
            
def update_customer(list_customer):
    while True:
        update_id = validate_input("Nhập vào mã khách hàng cần cập nhật: ", "str", "Mã khách hàng").strip().upper()
        for cus in list_customer:
            if update_id == cus.get("id"):
                update_phone = validate_input("Nhập vào số điện thoại khách hàng mới: ", "str", "Số điện thoại khách hàng").strip()
                update_total_spend = validate_input("Nhập vào tổng chi tiêu ban đầu: ", "int", "Tổng chi tiêu")
                update_bought_count = validate_input("Nhập vào số lần mua ban đầu: ", "int", "Số lần mua")

                cus["phone"] = update_phone
                cus["total_spend"] = update_total_spend
                cus["bought_count"] = update_bought_count
                cus["discount"] = classify_discount(update_total_spend)
                cus["rank"] = classify_rank(update_total_spend)

                print("Cập nhật thành công")
                return
        else:
            print("Không tìm thấy mã khách hàng!")
            return

def delete_custormer(list_customer):
    while True:
        del_id = validate_input("Nhập vào mã khách hàng cần xóa: ", "str", "Mã khách hàng").strip().upper()
        for index, cus in enumerate(list_customer):
            if del_id == cus.get("id"):
                access = input("Bận có chắc chắn muốn xóa khách hàng này khỏi hệ thống (Y/N): ")
                if access == "Y" or access == "y":
                    list_customer.pop(index)
                    print("Đã xóa khách hàng thành công!")
                    return
                elif access == "N" or access == "n":
                    print("Đã hủy việc xóa khách hàng!")
                    return
                else:
                    print("Lựa chọn không hợp lệ!")
                    break
        else:
            print("Không tìm thấy khách hàng!")
            break

def sreach_customer(list_customer):
    sreach_input = validate_input("Nhập mã khách hàng hoặc tên khách hàng cần tìm kiếm: ", "str", "Mã hoặc Tên khách hàng")
    find_customer = []
    for index, cus in enumerate(list_customer):
        if sreach_input.strip().upper() == cus.get("id") or sreach_input.strip().lower() in cus.get("name"):
            find_customer.append(cus)
        else:
            print("Không tìm thấy khách hàng!")
            break
    display_list_customer(find_customer)

def statistic_customer(list_customer):
    diamonds = 0
    gold = 0
    silver = 0
    copper = 0

    for cus in list_customer:
        if cus.get("rank") == "Kim cương":
            diamonds += 1
        if cus.get("rank") == "Vàng":
            gold += 1
        if cus.get("rank") == "Bạc":
            silver += 1
        if cus.get("rank") == "Đồng":
            copper += 1

    print("Khách hàng thuộc nhóm kim cương:", diamonds)
    print("Khách hàng thuộc nhóm vàng:", gold)
    print("Khách hàng thuộc nhóm bạc:", silver)
    print("Khách hàng thuộc nhóm đồng:", copper)


def main():
    list_customer = [
        {
            "id": "KH001",
            "name": "Tran Minh Cuong",
            "phone": "0987654321",
            "total_spend": 12500000,
            "bought_count": 5,
            "discount": 0.05,
            "rank": "Vàng"
        }

    ]
    while True:
        menu()
        choice = input("Nhập vào lựa chọn: ")

        match choice:
            case "1":
                display_list_customer(list_customer)
            case "2":
                add_customer(list_customer)
            case "3":
                update_customer(list_customer)
            case "4":
                delete_custormer(list_customer)
            case "5":
                sreach_customer(list_customer)
            case "6":
                statistic_customer(list_customer)
            case "7":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()