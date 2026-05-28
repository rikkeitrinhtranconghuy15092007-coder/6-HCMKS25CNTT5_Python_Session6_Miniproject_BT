# Phần I: Khởi tạo hệ thống
laptop_stock = 0
phone_stock = 0
tablet_stock = 0

# Phần II: Xây dựng Menu điều hướng bằng vòng lặp vô hạn
while True:
    print("\n=== HỆ THỐNG QUẢN LÝ KHO ===")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    # ----------------------------------------------------
    # Phần V: Xem báo cáo tồn kho
    if choice == '1':
        print("\n--- BÁO CÁO TỒN KHO ---")

        # In Laptop và sử dụng vòng lặp for để vẽ biểu đồ dấu sao (*)
        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print() # Lệnh này để in xuống dòng

        # In Phone
        print(f"Phone ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        # In Tablet
        print(f"Tablet ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

    # ----------------------------------------------------
    # Phần III & IV: Nhập kho
    elif choice == '2':
        print("\n--- NHẬP KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        item_choice = input("Chọn mặt hàng (1-3): ")

        if item_choice == '1' or item_choice == '2' or item_choice == '3':
            quantity = -1
            # Vòng lặp xác thực dữ liệu: Yêu cầu nhập lại nếu số lượng < 0
            while quantity < 0:
                quantity = int(input("Nhập số lượng cần thêm: "))
                if quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")

            # Cộng dồn số lượng tương ứng
            if item_choice == '1':
                laptop_stock += quantity
            elif item_choice == '2':
                phone_stock += quantity
            elif item_choice == '3':
                tablet_stock += quantity
            print("Nhập kho thành công!")
        else:
            print("Lựa chọn không hợp lệ!")

    # ----------------------------------------------------
    # Phần III & IV: Xuất kho
    elif choice == '3':
        print("\n--- XUẤT KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        item_choice = input("Chọn mặt hàng (1-3): ")

        if item_choice == '1' or item_choice == '2' or item_choice == '3':
            quantity = -1
            # Vòng lặp xác thực dữ liệu: Yêu cầu nhập lại nếu số lượng < 0
            while quantity < 0:
                quantity = int(input("Nhập số lượng cần xuất: "))
                if quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")

            # Kiểm tra xem có đủ hàng để xuất không, nếu đủ thì mới trừ đi
            if item_choice == '1':
                if quantity > laptop_stock:
                    print("Không đủ hàng!")
                else:
                    laptop_stock -= quantity
                    print("Xuất kho thành công!")

            elif item_choice == '2':
                if quantity > phone_stock:
                    print("Không đủ hàng!")
                else:
                    phone_stock -= quantity
                    print("Xuất kho thành công!")

            elif item_choice == '3':
                if quantity > tablet_stock:
                    print("Không đủ hàng!")
                else:
                    tablet_stock -= quantity
                    print("Xuất kho thành công!")
        else:
            print("Lựa chọn không hợp lệ!")

    # ----------------------------------------------------
    # Phần V: Cảnh báo tồn kho thấp
    elif choice == '4':
        print("\n--- CẢNH BÁO ---")
        # Sử dụng các lệnh if độc lập để kiểm tra từng biến một
        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")
        if phone_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone_stock} sản phẩm)")
        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet_stock} sản phẩm)")

    # ----------------------------------------------------
    # Thoát chương trình
    elif choice == '5':
        print("Thoát chương trình. Hẹn gặp lại!")
        break # Thoát khỏi vòng lặp vô hạn

    # Bắt lỗi nếu người dùng nhập sai menu (VD: phím 6)
    else:
        print("Lựa chọn sai! Vui lòng nhập từ 1 đến 5.")