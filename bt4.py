order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    check_decision = input("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====\n"
                         "1. Hiển thị danh sách đơn hàng\n"
                         "2. Cập nhật danh sách đơn hàng\n"
                         "3. Thống kê đơn hàng theo trạng thái\n"
                         "4. Thoát chương trình\n"
                         "Lựa chọn của bạn: "
                         )
    if check_decision == "" or check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                if len(order_list) > 0:
                    for i in order_list:
                        print(f"{order_list.index(i)+1}. {i}\n")
                else:
                    print("Danh sách đơn hàng hiện đang trống.")
            case 2:
                while True:
                    choice = int(input("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----\n"
                                    "1. Thêm đơn hàng mới\n"
                                    "2. Sửa đơn hàng theo vị trí\n"
                                    "3. Xóa đơn hàng theo vị trí\n"
                                    "4. Quay lại menu chính\n"
                                    "Lựa chọn của bạn: "
                                    ))
                    match choice:
                        case 1:
                            new_id = input("Nhập vào mã đơn hàng mới: ").strip().upper()
                            new_status = input(f"Nhập vào trạng thái của đơn hàng {new_id}: ").strip().upper()
                            new_combination = new_id + " - "+ new_status
                            order_list.append(new_combination)
                        case 2:
                            check_index = input("Nhập vào index của đơn hàng muốn sửa: ").strip()
                            if check_index.isalpha():
                                print(f"Vị trí index không hợp lệ (0 - {len(order_list) - 1})")
                            else:
                                change_index = int(check_index)
                                if change_index < 0 or change_index > len(order_list) - 1:
                                    print(f"Vị trí index không hợp lệ (0 - {len(order_list) - 1})")
                                else:
                                    new_id = input("Nhập vào mã đơn hàng mới: ").strip().upper()
                                    new_status = input(f"Nhập vào trạng thái của đơn hàng {new_id}: ").strip().upper()
                                    new_combination = new_id + " - "+ new_status
                                    order_list[change_index] = new_combination
                        case 3:
                            check_index = input("Nhập vào index của đơn hàng muốn xóa: ").strip()
                            if check_index.isalpha():
                                print(f"Vị trí index không hợp lệ (0 - {len(order_list) - 1})")
                            else:
                                del_index = int(check_index)
                                if del_index < 0 or del_index > len(order_list) - 1 or check_index.isalpha():
                                    print(f"Vị trí index không hợp lệ (0 - {len(order_list) - 1})")
                                else:
                                    recent_del = order_list.pop(del_index)
                                    print(f"Đơn hàng vừa bị xóa: {recent_del}")
                        case 4:
                            print("Quay lại menu chính")
                            break
                        case _:
                            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            case 3:
                count_pending = 0
                count_delivering = 0
                count_cancelled = 0
                count_completed = 0
                for i in order_list:
                    if i.split("-")[1].strip() == "PENDING":
                        count_pending+=1
                    elif i.split("-")[1].strip() == "DELIVERING":
                        count_delivering+=1
                    elif i.split("-")[1].strip() == "COMPLETED":
                        count_completed+=1
                    elif i.split("-")[1].strip() == "CANCELLED":
                        count_cancelled+=1
                print("===== THỐNG KÊ ĐƠN HÀNG =====\n"
                    f"PENDING: {count_pending}\n"
                    f"DELIVERING: {count_delivering}\n"
                    f"COMPLETED: {count_completed}\n"
                    f"CANCELLED: {count_cancelled}\n"
                    f"Tổng số đơn hàng: {len(order_list)}"
                    )
            case 4:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

'''
Cách giải quyết các vấn đề đưa ra:
    Bẫy 1 — Người dùng nhập mã đơn hàng hoặc trạng thái bị thừa khoảng trắng, viết thường
        sử dụng strip và upper để tránh 2 lỗi trên
    Bẫy 2 — Người dùng nhập sai vị trí khi sửa hoặc xóa
        sử dụng if-else để kiểm tra với điều kiện < 0 hoặc > độ dài của list
    Bẫy 3 — Người dùng nhập chữ thay vì số ở vị trí
        Sử dụng isalpha kết hợp với if-else để tránh lỗi này 
    Bẫy 4 — Người dùng nhập sai lựa chọn menu
        dùng trường hợp case _ để báo lỗi, sử dụng isalpha để phát hiện nhập chữ trong menu nếu không phải gán lại kiểu dữ liệu int để match-case 
'''