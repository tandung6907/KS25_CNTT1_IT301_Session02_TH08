"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import (
    make_vouchers,
    issue,
    total_value,
    find_duplicates_v1,
    find_duplicates_v2,
    benchmark,
)

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    # ĐÃ SỬA: xử lý hai cách xem lô và kiểm tra k trước khi hiển thị.
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        displayed_vouchers = vouchers
    elif choice == "2":
        raw_count = input("Số voucher cần xem: ").strip()
        try:
            count = int(raw_count)
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if count <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        displayed_vouchers = list(reversed(vouchers[-count:]))
    else:
        print("Lựa chọn không hợp lệ.")
        return

    for index, (code, value) in enumerate(displayed_vouchers, start=1):
        print(f"{index}. {code} | {value}k")

    if choice == "1":
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    # ĐÃ SỬA: hiển thị kết quả tìm trùng theo đúng thứ tự mã tăng dần.
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not duplicates:
        print("Không có mã trùng.")
        return
    details = ", ".join(f"{code} ({count} lần)" for code, count in duplicates)
    print(f"Mã trùng: {details}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    # ĐÃ SỬA: hiển thị thời gian và tỷ lệ tăng so với kích thước trước.
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous_v1 = previous_v2 = None
    for size, v1_ms, v2_ms in rows:
        v1_text = f"{v1_ms:.1f}"
        v2_text = f"{v2_ms:.1f}"
        if previous_v1 is not None and previous_v2 is not None:
            v1_text += f" (x{v1_ms / previous_v1:.1f})"
            v2_text += f" (x{v2_ms / previous_v2:.1f})"
        print(f"{size} | {v1_text} | {v2_text}")
        previous_v1, previous_v2 = v1_ms, v2_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    # ĐÃ SỬA: giữ chương trình chạy sau lựa chọn sai hoặc dữ liệu không hợp lệ.
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị (nghìn đồng): ")
            try:
                voucher = issue(vouchers, code_text, value_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(
                    f"Đã phát {voucher[0]} trị giá {voucher[1]}k. "
                    f"Lô có {len(vouchers)} voucher."
                )
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
