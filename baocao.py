order_list = [
  {'id': 'HD01',
   'agent_name': 'Dai ly Hoang Long',
   'total_amount': 45000000,
   'status': 'Paid'},
  {'id': 'HD02',
   'agent_name': 'Tap hoa Minh Thu',
   'total_amount': 15000000,
   'status': 'Unpaid'}
]
def display_orders(order_list):
    if len(order_list) == 0:
        print("\n[ERROR] Danh sách đơn hàng đang trống!")
        return
    print("\n================ DANH SÁCH ĐƠN HÀNG ================")
    print(f"{'MÃ ĐƠN':<10}{'TÊN ĐẠI LÝ':<25}{'GIÁ TRỊ':>15}{'TRẠNG THÁI':>15}")
    print("-" * 65)

    for order in order_list:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<25}"
            f"{order['price']:>15,} VND"
            f"{order['status']:>15}"
        )
def create_order(order_list):
    print("\n========== TẠO MỚI ĐƠN HÀNG ==========")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()

        if order_id == "":
            print("[ERROR] Mã đơn hàng không được để trống!")
            continue
        break
    for order in order_list:
        if order["id"] == order_id:
            print("\n[ERR-01] Mã đơn hàng đã tồn tại!")
            return
    while True:
        agent_name = input("Nhập tên đại lý: ").strip()

        if agent_name == "":
            print("[ERROR] Tên đại lý không được để trống!")
            continue

        break
    while True:
        try:
            order_price = int(input("Nhập giá trị đơn hàng: "))

            if order_price <= 0:
                print("[ERROR] Giá trị đơn hàng phải lớn hơn 0!")
                continue

            break

        except ValueError:
            print("[ERROR] Giá trị đơn hàng phải là số nguyên!")
    new_order = {
        "id": order_id,
        "name": agent_name,
        "price": order_price,
        "status": "Unpaid"
    }
    order_list.append(new_order)

    print("\n[SUCCESS] Tạo đơn hàng thành công!")


def update_payment_status(order_list):
    """
    Cập nhật trạng thái thanh toán
    """
    print("\n========== CẬP NHẬT THANH TOÁN ==========")

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in order_list:
        if order["id"] == order_id:
            if order["status"] == "Paid":
                print("\n[ERR-04] Đơn hàng đã được thanh toán trước đó!")
                return
            order["status"] = "Paid"
            print("\n[SUCCESS] Cập nhật trạng thái thanh toán thành công!")
            return
    print("\n[ERR-03] Không tìm thấy mã đơn hàng!")
def calculate_revenue(order_list):
    total_revenue = 0
    for order in order_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]
    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_amount = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_amount


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:

        print("\n========== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ==========")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính doanh thu & chiết khấu")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Nhập lựa chọn của bạn: "))

            match choice:

                case 1:
                    display_orders(orders)

                case 2:
                    create_order(orders)

                case 3:
                    update_payment_status(orders)

                case 4:
                    revenue, discount_percent, discount_amount = calculate_revenue(orders)

                    print("\n========== THỐNG KÊ DOANH THU ==========")
                    print(f"Tổng doanh thu thực tế: {revenue:,.0f} VND")
                    print(f"Phần trăm chiết khấu: {discount_percent}%")
                    print(f"Số tiền chiết khấu: {discount_amount:,.0f} VND")

                case 5:
                    print("\nCảm ơn bạn đã sử dụng hệ thống!")
                    break

                case _:
                    print("\n[ERROR] Lựa chọn không hợp lệ!")

        except ValueError:
            print("\n[ERROR] Vui lòng nhập số hợp lệ!")
main()

