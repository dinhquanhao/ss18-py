products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]


def show_products(products_list):
    if not products_list:
        print("\nCửa hàng hiện chưa có sản phẩm nào!")
        return

    print("\n===== DANH SÁCH SẢN PHẨM =====")
    print(f"{'ID':<10}{'Tên sản phẩm':<25}{'Giá bán':>10}")
    print("-" * 45)

    for product in products_list:
        print(
            f"{product['id']:<10}"
            f"{product['name']:<25}"
            f"{product['price']:>10,}"
        )


def add_product(products_list):
    print("\n===== THÊM SẢN PHẨM =====")

    # Nhập ID
    while True:
        new_id = input("Nhập ID sản phẩm: ").strip()

        if not new_id:
            print("ID không được để trống!")
            continue

        if any(product['id'] == new_id for product in products_list):
            print("ID đã tồn tại!")
            continue

        break

    # Nhập tên
    while True:
        new_name = input("Nhập tên sản phẩm: ").strip()

        if not new_name:
            print("Tên sản phẩm không được để trống!")
            continue

        break

    # Nhập giá
    while True:
        try:
            new_price = int(input("Nhập giá bán: "))

            if new_price <= 0:
                print("Giá bán phải lớn hơn 0!")
                continue

            break

        except ValueError:
            print("Giá bán phải là số nguyên!")

    new_product = {
        'id': new_id,
        'name': new_name,
        'price': new_price
    }

    products_list.append(new_product)
    print("Thêm sản phẩm thành công!")


def update_price(products_list):
    print("\n===== CẬP NHẬT GIÁ =====")

    product_id = input("Nhập ID sản phẩm cần cập nhật: ").strip()

    for product in products_list:
        if product['id'] == product_id:

            while True:
                try:
                    new_price = int(input("Nhập giá mới: "))

                    if new_price <= 0:
                        print("Giá phải lớn hơn 0!")
                        continue

                    break

                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            product['price'] = new_price
            print("Cập nhật giá thành công!")
            return

    print(f"Không tìm thấy sản phẩm có mã {product_id}!")


while True:
    print("\n===== QUẢN LÝ CỬA HÀNG TIỆN LỢI =====")
    print("1. Xem danh sách sản phẩm")
    print("2. Thêm mới sản phẩm")
    print("3. Cập nhật giá sản phẩm")
    print("4. Thoát")

    choice = input("Chọn chức năng: ").strip()

    match choice:
        case "1":
            show_products(products)

        case "2":
            add_product(products)

        case "3":
            update_price(products)

        case "4":
            print("Đã thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")