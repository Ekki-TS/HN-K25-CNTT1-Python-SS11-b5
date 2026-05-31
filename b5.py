product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]
 

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i, p in enumerate(product_list, start=1):
                # Tính trạng thái tồn kho
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | "
                      f"Giá: {p['price']} | Tồn kho: {p['quantity']} | "
                      f"Đã bán: {p['sold']} | Đổi trả: {p['returned']} | "
                      f"Giảm giá: {p['discount']}% | Trạng thái: {status}")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        # Tìm sản phẩm
        found_product = False
        for p in product_list:
            if p["product_id"] == product_id:
                found_product = p
                break

        if not found_product:                                    # bẫy 2
            print("Không tìm thấy sản phẩm cần bán.")
        else:
            qty_input = input("Nhập số lượng khách mua: ").strip()

            if not qty_input.isdigit() or int(qty_input) == 0:  # bẫy 3
                print("Số lượng mua không hợp lệ.")
            elif int(qty_input) > found_product["quantity"]:     # bẫy 4
                print("Số lượng trong kho không đủ để bán.")
            else:
                qty = int(qty_input)
                # Tính giá sau giảm
                price_after_discount = found_product["price"] * (100 - found_product["discount"]) / 100
                total = price_after_discount * qty

                # Cập nhật dữ liệu
                found_product["quantity"] -= qty
                found_product["sold"]     += qty
                print(f"Bán thành công! Tổng tiền khách cần thanh toán: {total} VNĐ")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()

        # Tìm sản phẩm
        found_product = False
        for p in product_list:
            if p["product_id"] == product_id:
                found_product = p
                break

        if not found_product:                                    # bẫy 4
            print("Không tìm thấy sản phẩm cần đổi trả.")
        else:
            qty_input = input("Nhập số lượng đổi/trả: ").strip()

            if not qty_input.isdigit() or int(qty_input) == 0:  # số không hợp lệ
                print("Số lượng đổi/trả không hợp lệ.")
            elif int(qty_input) > found_product["sold"]:         # bẫy 5
                print("Số lượng đổi/trả không được vượt quá số lượng đã bán.")
            else:
                qty = int(qty_input)
                # Tính tiền hoàn lại
                price_after_discount = found_product["price"] * (100 - found_product["discount"]) / 100
                refund = price_after_discount * qty

                # Cập nhật dữ liệu
                found_product["sold"]     -= qty
                found_product["quantity"] += qty
                found_product["returned"] += qty
                print(f"Đổi trả thành công! Số tiền hoàn lại: {refund} VNĐ")

    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()

        # Tìm sản phẩm
        found_product = False
        for p in product_list:
            if p["product_id"] == product_id:
                found_product = p
                break

        if not found_product:
            print("Không tìm thấy sản phẩm.")
        else:
            discount_input = input("Nhập phần trăm giảm giá (0 - 70): ").strip()

            if not discount_input.isdigit():                     # bẫy 6
                print("Phần trăm giảm giá không hợp lệ.")
            elif int(discount_input) < 0 or int(discount_input) > 70:
                print("Phần trăm giảm giá không hợp lệ.")
            else:
                found_product["discount"] = int(discount_input)
                print(f"Áp dụng giảm giá {discount_input}% cho {found_product['product_name']} thành công!")

    elif choice == "5":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        # Tìm sản phẩm
        found_product = False
        for p in product_list:
            if p["product_id"] == product_id:
                found_product = p
                break

        if not found_product:
            print("Không tìm thấy sản phẩm cần nhập kho.")
        else:
            qty_input = input("Nhập số lượng nhập thêm: ").strip()

            if not qty_input.isdigit() or int(qty_input) == 0:
                print("Số lượng nhập kho không hợp lệ.")
            else:
                qty = int(qty_input)
                found_product["quantity"] += qty
                print(f"Nhập kho thành công! Tồn kho mới của {found_product['product_name']}: {found_product['quantity']}")

    elif choice == "6":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")