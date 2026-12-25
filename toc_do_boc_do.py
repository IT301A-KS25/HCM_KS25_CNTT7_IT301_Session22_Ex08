"""Tốc độ bốc dỡ nhỏ nhất ở cảng Gemadept: hai giải pháp cùng kết quả (thử lần lượt, tìm nhị phân trên đáp án), đo so sánh."""
import random
import timeit


def make_ships():
    """Có sẵn. Dữ liệu mẫu: các tàu chờ cập bến theo thứ tự, mỗi tàu là (mã tàu, số container)."""
    return [("GMD01", 340), ("GMD02", 125), ("GMD03", 610), ("GMD04", 90), ("GMD05", 455)]


def hours_needed(ships, speed):
    """Có sẵn. Tổng số giờ khi bốc dỡ speed container mỗi giờ: mỗi tàu cần ceil(container / speed) giờ, các tàu làm lần lượt."""
    return sum((count + speed - 1) // speed for _, count in ships)


def check_hours(text):
    """Có sẵn. Số giờ là số nguyên từ 1 đến 10000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 10000:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến 10000")
    return int(t)


def check_feasible(ships, hours):
    """Báo lỗi khi không có tàu, hoặc khi số giờ ít hơn số tàu (mỗi tàu cần ít nhất 1 giờ)."""
    if len(ships) == 0:
        raise ValueError("Chưa có tàu nào")

    if hours < len(ships):
        raise ValueError("Không thể xong %d tàu trong %d giờ" % (len(ships), hours))


def min_speed_v1(ships, hours):
    """Giải pháp 1: thử speed = 1, 2, 3, ... đến khi kịp; trả (speed nhỏ nhất, số lần gọi hours_needed)."""
    check_feasible(ships, hours)

    max_count = 0
    for code, count in ships:
        if count > max_count:
            max_count = count

    checks = 0

    for speed in range(1, max_count + 1):
        total = hours_needed(ships, speed)
        checks += 1

        if total <= hours:
            return speed, checks


def min_speed_v2(ships, hours):
    """Giải pháp 2: cùng kết quả; tìm nhị phân trên đoạn tốc độ [1, số container lớn nhất của một tàu].

    Tốc độ càng lớn thì số giờ càng ít (đơn điệu), nên tìm vị trí đầu tiên "kịp". Trả (speed, số lần gọi hours_needed).
    """
    check_feasible(ships, hours)

    max_count = 0
    for code, count in ships:
        if count > max_count:
            max_count = count

    left = 1
    right = max_count
    checks = 0

    while left < right:
        mid = (left + right) // 2

        total = hours_needed(ships, mid)
        checks += 1

        if total <= hours:
            right = mid
        else:
            left = mid + 1

    return left, checks


def choose(which):
    """Trả hàm của giải pháp which ("1" hoặc "2")."""
    which = which.strip()

    if which == "1":
        return min_speed_v1

    if which == "2":
        return min_speed_v2

    raise ValueError("Giải pháp phải là 1 hoặc 2")


def add_ship(ships, code, count_text):
    """Thêm tàu vào cuối hàng chờ: mã GMD + 2 chữ số không trùng, số container nguyên 1 đến 5000; trả mã."""
    code = code.strip().upper()

    if (
        len(code) != 5
        or not code.startswith("GMD")
        or code[3] not in "0123456789"
        or code[4] not in "0123456789"
    ):
        raise ValueError("Mã tàu phải có dạng GMD và 2 chữ số")

    for old_code, count in ships:
        if old_code == code:
            raise ValueError("Mã tàu đã có: " + code)

    text = count_text.strip()

    if not text.isdigit() or not 1 <= int(text) <= 5000:
        raise ValueError("Số container phải là số nguyên từ 1 đến 5000")

    ships.append((code, int(text)))

    return code


def fake_ships(rng, count):
    """Có sẵn. count tàu giả, mỗi tàu 1 đến 5000 container."""
    return [("T%05d" % k, rng.randint(1, 5000)) for k in range(count)]


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2, lần kiểm tra 1, lần kiểm tra 2); số giờ = 3n; hạt giống 20."""
    rng = random.Random(20)
    results = []

    for n in sizes:
        ships = fake_ships(rng, n)
        hours = 3 * n

        def run_v1():
            return min_speed_v1(ships, hours)

        def run_v2():
            return min_speed_v2(ships, hours)

        time1 = timeit.timeit(run_v1, number=1) * 1000
        time2 = timeit.timeit(run_v2, number=1) * 1000

        speed1, checks1 = min_speed_v1(ships, hours)
        speed2, checks2 = min_speed_v2(ships, hours)

        results.append((
            n,
            round(time1, 1),
            round(time2, 1),
            checks1,
            checks2
        ))

    return results
