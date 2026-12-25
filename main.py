"""Chương trình menu dòng lệnh tính tốc độ bốc dỡ Gemadept. Chạy: python main.py"""
from toc_do_boc_do import make_ships, hours_needed, check_hours, choose, add_ship, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====")
    print("1. Xem hàng chờ cập bến")
    print("2. Thêm tàu")
    print("3. Chọn giải pháp")
    print("4. Tìm tốc độ nhỏ nhất")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ships = make_ships()
    solution = choose("2")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            match choice:
                case "1":
                    for code, count in ships:
                        print("%s | %d container" % (code, count))

                case "2":
                    code = input("Mã tàu: ").strip().upper()
                    count = input("Số container: ")

                    new_code = add_ship(ships, code, count)
                    print("Đã thêm %s" % new_code)

                case "3":
                    selected = input("Chọn giải pháp (1 hoặc 2): ")
                    solution = choose(selected.strip())

                    if selected.strip() == "1":
                        print("Đang dùng giải pháp 1")
                    else:
                        print("Đang dùng giải pháp 2")

                case "4":
                    hours_text = input("Số giờ: ")
                    hours = check_hours(hours_text)

                    speed, checks = solution(ships, hours)
                    total = hours_needed(ships, speed)

                    print(
                        "Tốc độ nhỏ nhất: %d container/giờ, tổng %d/%d giờ"
                        % (speed, total, hours)
                    )

                    if solution == choose("1"):
                        print("Giải pháp 1: %d lần kiểm tra" % checks)
                    else:
                        print("Giải pháp 2: %d lần kiểm tra" % checks)

                case "5":
                    print(
                        "n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2"
                    )

                    results = benchmark()

                    for n, time1, time2, checks1, checks2 in results:
                        print(
                            "%d | %.1f | %.1f | %d | %d"
                            % (n, time1, time2, checks1, checks2)
                        )

                case "6":
                    print("Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
