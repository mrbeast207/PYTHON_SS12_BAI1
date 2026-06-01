cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

while True:
    print("\n" + "="*50)
    print("      SHOPEE CART MANAGEMENT CLI")
    print("="*50)
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("="*50)
    
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    if choice not in ["1", "2", "3", "4", "5"]:
        print("[LỖI] Lựa chọn không hợp lệ! Vui lòng nhập đúng số từ 1 đến 5.")
        continue

    if choice == "1":
        if len(cart_items) == 0:
            print("\n[THÔNG BÁO] Giỏ hàng hiện tại đang trống.")
        else:
            print("\n" + "-"*85)
            print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Số lượng':<10} | {'Đơn giá (VND)':<15} | {'Thành tiền (VND)':<15}")
            print("-"*85)
            
            total_quantity = 0
            total_amount = 0
            
            for item in cart_items:
                subtotal = item["number"] * item["price"]
                total_quantity += item["number"]
                total_amount += subtotal
                print(f"{item['id']:<10} | {item['name']:<25} | {item['number']:<10} | {item['price']:<15,} | {subtotal:<15,}")
                
            print("-"*85)
            print(f"Tổng số lượng tất cả sản phẩm: {total_quantity}")
            print(f"Tổng tiền toàn bộ giỏ hàng  : {total_amount:,} VND")
            print("-"*85)

    elif choice == "2":
        print("\n--- THÊM / TĂNG SỐ LƯỢNG SẢN PHẨM ---")
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()
        str_number = input("Nhập số lượng: ").strip()
        str_price = input("Nhập đơn giá (VND): ").strip()
        
        if not str_number.isdigit() or not str_price.isdigit():
            print("[LỖI] Số lượng và đơn giá phải là số nguyên dương hợp lệ! Thao tác thất bại.")
            continue
            
        product_number = int(str_number)
        product_price = int(str_price)
        
        if product_number == 0:
            print("[LỖI] Số lượng nhập phải lớn hơn 0. Thao tác thất bại!")
            continue
            
        is_existed = False
        for item in cart_items:
            if item["id"] == product_id:
                item["number"] += product_number
                is_existed = True
                print(f"[THÀNH CÔNG] Mã sản phẩm {product_id} đã tồn tại. Đã cộng dồn thêm {product_number} vào giỏ hàng.")
                break
                
        if not is_existed:
            new_item = {
                "id": product_id,
                "name": product_name,
                "number": product_number,
                "price": product_price
            }
            cart_items.append(new_item)
            print(f"[THÀNH CÔNG] Đã thêm mới sản phẩm {product_id} vào giỏ hàng.")

    elif choice == "3":
        print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
        product_id = input("Nhập mã sản phẩm cần sửa: ").strip().upper()
        str_new_number = input("Nhập số lượng mới: ").strip()
        
        if not str_new_number.isdigit():
            print("[LỖI] Số lượng phải là số nguyên dương hợp lệ! Thao tác thất bại.")
            continue
            
        new_number = int(str_new_number)
        if new_number == 0:
            print("[LỖI] Số lượng cập nhật phải lớn hơn 0. Thao tác thất bại!")
            continue
            
        is_found = False
        for item in cart_items:
            if item["id"] == product_id:
                item["number"] = new_number
                is_found = True
                print(f"[THÀNH CÔNG] Đã cập nhật số lượng sản phẩm {product_id} thành {new_number}.")
                break
                
        if not is_found:
            print("[THÔNG BÁO] Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":
        print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
        product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
        
        is_found = False
        for item in cart_items:
            if item["id"] == product_id:
                cart_items.remove(item)
                is_found = True
                print(f"[THÀNH CÔNG] Đã xóa hoàn toàn sản phẩm {product_id} khỏi giỏ hàng.")
                break
                
        if not is_found:
            print("[THÔNG BÁO] Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("\n[CẢM ƠN] Đã sử dụng module Shopee Cart Management CLI. Tạm biệt!")
        break