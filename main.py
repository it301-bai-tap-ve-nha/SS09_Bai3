"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def check_menu():
    """Menu phụ chức năng 3: 1 kiểm tra nhanh (Hợp lệ / Không hợp lệ), 2 kiểm tra chi tiết vị trí lỗi."""
    print("1. Kiểm tra nhanh  2. Kiểm tra chi tiết")
    sub_choice = input("Chọn cách kiểm tra: ").strip()
    match sub_choice:
        case "1":
            sample = input("Nhập mẫu cần kiểm tra: ")
            print("Hợp lệ" if is_balanced(sample) else "Không hợp lệ")
        case "2":
            sample = input("Nhập mẫu cần kiểm tra: ")
            error_msg = check_template(sample)
            print("Hợp lệ" if error_msg is None else error_msg)
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                if not templates:
                    print("Chưa có mẫu in nào.")
                else:
                    for idx, item in enumerate(templates, start=1):
                        print(f"{idx}. {item}")
                    print(f"Tổng: {len(templates)} mẫu")
            case "2":
                raw_text = input("Nhập mẫu in mới: ")
                try:
                    add_template(templates, raw_text)
                    print(f"Đã thêm mẫu {len(templates)}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                check_menu()
            case "4":
                print("Đã lưu các mẫu in. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()