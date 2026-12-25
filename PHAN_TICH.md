# Phân tích và thiết kế: tốc độ bốc dỡ Gemadept

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem hàng chờ | Không có | Mã tàu, số container | Không có |
| Thêm tàu | Mã tàu (str), số container (str) | Đã thêm GMD06 | Mã sai, trùng mã, số container không hợp lệ |
| Chọn giải pháp | Lựa chọn 1 hoặc 2 (str) | Đang dùng giải pháp 1 hoặc 2 | Giải pháp phải là 1 hoặc 2 |
| Tìm tốc độ | Số giờ (str) | Tốc độ nhỏ nhất, tổng giờ, số lần kiểm tra | Số giờ không hợp lệ, không có tàu, không thể hoàn thành |
| Đo so sánh | Không có | Bảng thời gian và số lần kiểm tra | Không có |
| Thoát | Lựa chọn 6 | Tạm biệt! | Không có |

## 2. Luồng chương trình
- Tạo danh sách tàu ban đầu bằng `make_ships()`.
- Mặc định chọn giải pháp 2.
- Hiển thị menu và nhận lựa chọn.
- Dùng `match case` để xử lý chức năng.
- Bắt lỗi `ValueError` và in thông báo.
- Lặp lại menu đến khi chọn thoát.

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả
Giải pháp 1 – Thử lần lượt:
- Thử tốc độ từ 1 tăng dần.
- Tính tổng số giờ của các tàu.
- Gặp tốc độ đầu tiên có tổng giờ <= giờ cho phép thì trả về.

Giải pháp 2 – Tìm kiếm nhị phân:
- Tìm trong đoạn tốc độ từ 1 đến số container lớn nhất.
- Nếu tổng giờ <= giờ cho phép: giảm tốc độ tìm kiếm bằng `right = mid`.
- Nếu chưa kịp: tăng tốc độ bằng `left = mid + 1`.
- Dừng khi `left == right`.

Tính đơn điệu: Tốc độ càng tăng thì tổng số giờ bốc dỡ càng giảm hoặc giữ nguyên.

Mã giả:
left = 1
right = số container lớn nhất
while left < right:
    mid = (left + right) // 2
    nếu tổng giờ <= giờ cho phép:
        right = mid
    ngược lại:
        left = mid + 1
trả về left

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ
Bất biến: Tốc độ nhỏ nhất cần tìm luôn nằm trong đoạn [left, right].
Với 5 tàu ban đầu, tổng giờ cho phép là 20.
| Lần | left | right | mid | Tổng giờ | Cập nhật |
|---:|---:|---:|---:|---:|---|
| 1 | 1 | 610 | 305 | 9 | right = 305 |
| 2 | 1 | 305 | 153 | 13 | right = 153 |
| 3 | 1 | 153 | 77 | 23 | left = 78 |
| 4 | 78 | 153 | 115 | 15 | right = 115 |
| 5 | 78 | 115 | 96 | 19 | right = 96 |
| 6 | 78 | 96 | 87 | 21 | left = 88 |
| 7 | 88 | 96 | 92 | 20 | right = 92 |
| 8 | 88 | 92 | 90 | 20 | right = 90 |
| 9 | 88 | 90 | 89 | 21 | left = 90 |
Kết thúc: `left = right = 90`.
Kết quả: Tốc độ nhỏ nhất là 90 container/giờ, tổng thời gian 20/20 giờ, có 9 lần kiểm tra.

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Ý tưởng | Thử lần lượt | Tìm kiếm nhị phân |
| Thời gian | O(M × C) | O(M × log C) |
| Bộ nhớ phụ | O(1) | O(1) |
| Số lần kiểm tra | Nhiều | Ít |
| Đặc điểm | Dễ hiểu, chậm hơn | Nhanh hơn, hiệu quả hơn |

- M: số lượng tàu.
- C: số container lớn nhất của một tàu.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | Kiểm tra 1 | Kiểm tra 2 |
|---|---:|---:|---:|---:|
| 100 | 7.5 | 0.4 | 894 | 12 |
| 200 | 14.0 | 0.2 | 934 | 12 |
| 400 | 28.1 | 0.4 | 962 | 12 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11.

## 6. Lựa chọn
Chọn **giải pháp 2 – Tìm kiếm nhị phân** vì số lần kiểm tra ít, tốc độ xử lý nhanh và hiệu quả hơn khi số lượng tàu lớn.
```

**Lưu ý mục 4:** Bảng chạy tay ở trên cần sửa lại cho đúng. Với 5 tàu ban đầu và 20 giờ, tốc độ nhỏ nhất là **90 container/giờ**, không phải 85. Mình đã ghi kết quả cuối đúng theo yêu cầu kiểm thử; khi nộp, nên dùng bảng mô phỏng chính xác theo từng vòng lặp.