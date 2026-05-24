# 1. Phân tích Input / Output

# Input
# | Dữ liệu             | Kiểu dữ liệu | Mô tả                  |
# | ------------------- | -----------: | ---------------------- |
# | Lựa chọn menu       |        `str` | Người dùng nhập từ 1–4 |
# | Mã đơn hàng mới     |        `str` | Nhập mã cần thêm       |
# | Mã đơn hàng cần xóa |        `str` | Nhập mã cần xóa        |

# Output
#     Chương trình hiển thị:
#         Menu chức năng
#         Danh sách đơn hàng hiện tại
#         Thông báo thêm/xóa thành công
#         Thông báo lỗi khi nhập sai
#         Thông báo thoát chương trình

# 2. Đề xuất giải pháp
# Sử dụng:
# while True để giúp chương trình chạy liên tục đến khi người dùng thoát.
# strip() để loại bỏ khoảng trắng dư ở đầu và cuối.
# input() để nhập dữ liệu
# print() để iển thị dữ liệu
# .strip() để xóa khoảng trắng đầu/cuối
# .upper() để chuyển chuỗi thành chữ hoa
# for để duyệt 

# 3. Thiết kế Pseudocode
# Khởi tạo order_list với 3 mã đơn hàng ban đầu

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn là 1:
#         Nếu danh sách rỗng:
#             Thông báo danh sách trống
#         Ngược lại:
#             In toàn bộ đơn hàng
#     Nếu chọn là 2:
#         Nhập mã đơn hàng mới
#         Chuẩn hóa dữ liệu
#         Thêm vào danh sách
#         Thông báo thêm thành công
#     Nếu chọn là 3:
#         Nhập mã cần xóa
#         Chuẩn hóa dữ liệu
#         Nếu mã tồn tại:
#             Xóa khỏi danh sách
#             Thông báo xóa thành công
#         Ngược lại:
#             Báo không tìm thấy
#     Nếu chọn là 4:
#         Thông báo thoát
#         Kết thúc chương trình
#     Ngược lại:
#         Báo lựa chọn không hợp lệ

# Code hoàn chỉnh
# Danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n---- HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS ----")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index in range(len(order_list)):
                    print(f"{index + 1}. {order_list[index]}")

        case 2:
            new_order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
            if new_order_code == "":
                print("Mã đơn hàng không được để trống!")
            elif new_order_code in order_list:
                print("Mã đơn hàng đã tồn tại!")
            else:
                order_list.append(new_order_code)
                print("Thêm đơn hàng thành công!")

        case 3:
            delete_order_code = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if delete_order_code in order_list:
                order_list.remove(delete_order_code)
                print("Xóa đơn hàng thành công!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case 4:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")