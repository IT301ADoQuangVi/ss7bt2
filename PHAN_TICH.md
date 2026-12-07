# PHÂN TÍCH BÀI 2: HỆ THỐNG SƠ ĐỒ GHẾ CGV

## 1. Mô hình dữ liệu

Phòng chiếu được biểu diễn bằng list hai chiều:

- List ngoài chứa các hàng A, B, C...
- Mỗi hàng là một list riêng, mỗi phần tử là một ghế.
- Dấu `.` biểu thị ghế trống, `X` biểu thị ghế đã đặt.
- Ví dụ phòng 5 hàng, 10 ghế có tổng cộng 50 phần tử.

Khởi tạo bằng list comprehension:

```python
hall = [["."] * cols for _ in range(rows)]
```

Cách này tạo một list mới cho từng hàng.

## 2. Input và Output của từng chức năng

| Chức năng | Input | Output khi thành công | Trường hợp lỗi |
|---|---|---|---|
| Xem sơ đồ | Không có | Sơ đồ từng hàng và số ghế trống/tổng số ghế | Không có dữ liệu nhập |
| Đặt ghế | Tên ghế, ví dụ `C5` | `Đã đặt ghế C5.` | Tên sai: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; ghế đã đặt: `Lỗi: Ghế C5 đã có người đặt` |
| Hủy ghế | Tên ghế, ví dụ `C5` | `Đã hủy ghế C5.` | Tên sai/ngoài phòng như trên; ghế trống: `Lỗi: Ghế C5 chưa được đặt` |
| Tìm ghế liền nhau | Số người k từ 1 đến 10 | Gợi ý khối ghế đầu tiên theo thứ tự hàng, cột | Không tìm thấy: `Không còn đủ ghế liền nhau.`; k sai: `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| Thoát | Chọn 5 | `Chúc quý khách xem phim vui vẻ!` | Không có |

Tên ghế không phân biệt chữ hoa/chữ thường và được bỏ khoảng trắng ở hai đầu. Các tên `5B`, `CC5`, chuỗi rỗng không đúng định dạng. Các tên `F1`, `A11`, `A0` đúng dạng nhưng nằm ngoài phòng 5 x 10.

Menu chỉ chấp nhận lựa chọn từ 1 đến 5. Dữ liệu không hợp lệ được thông báo và chương trình tiếp tục chạy, không kết thúc đột ngột.

## 3. Luồng xử lý

### 3.1. Khởi tạo phòng

1. Kiểm tra rows và cols là số nguyên trong giới hạn.
2. Tạo list ngoài với một list ghế mới cho mỗi hàng.
3. Tạo phòng mẫu 5 x 10.
4. Duyệt danh sách ghế đã đặt A3, A4, C5, C6, C7, E1 và gọi hàm đặt ghế.

### 3.2. Đọc và kiểm tra tên ghế

1. Kiểm tra dữ liệu đầu vào là chuỗi.
2. Xóa khoảng trắng đầu/cuối và chuyển thành chữ hoa.
3. Kiểm tra ký tự đầu là chữ cái ASCII và phần còn lại là chữ số.
4. Đổi chữ hàng thành chỉ số hàng; đổi số ghế thành chỉ số bắt đầu từ 0.
5. Kiểm tra hai chỉ số nằm trong kích thước phòng.

### 3.3. Đặt và hủy ghế

1. Gọi `parse_seat` để lấy chỉ số hàng và cột.
2. Đặt ghế: nếu ô là `X`, báo đã có người; nếu là `.`, đổi thành `X`.
3. Hủy ghế: nếu ô là `.`, báo chưa được đặt; nếu là `X`, đổi thành `.`.
4. Trả về tên ghế chuẩn hóa.

### 3.4. Đếm ghế trống

Duyệt tất cả các hàng và các ô, đếm số ô có giá trị `.`. Tổng số ghế là tổng độ dài các hàng.

### 3.5. Tìm khối ghế

1. Kiểm tra k là số nguyên hợp lệ và không lớn hơn số ghế mỗi hàng.
2. Duyệt lần lượt từng hàng từ A đến hàng cuối.
3. Trong mỗi hàng, duyệt từ trái sang phải và đếm số ghế trống liên tiếp.
4. Gặp ghế đã đặt thì đặt lại bộ đếm về 0.
5. Khi bộ đếm bằng k, trả về ghế đầu và ghế cuối của khối.
6. Duyệt hết mà không có kết quả thì trả về `None`.

Mỗi hàng chỉ được duyệt một lượt. Khối ghế không được nối qua hai hàng khác nhau.

## 4. Sơ đồ tham chiếu list

### 4.1. Cách tạo sai

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall ──> list ngoài
          ├── [0] ──┐
          └── [1] ──┴──> cùng một list hàng
                         [".", ".", "."]
```

Kiểm chứng:

```python
hall = [["."] * 3] * 2
print(hall[0] is hall[1])  # True
hall[0][0] = "X"
print(hall)               # [['X', '.', '.'], ['X', '.', '.']]
```

Hai vị trí hàng tham chiếu cùng một list. Vì vậy sửa một hàng làm hàng còn lại thay đổi theo.

### 4.2. Cách tạo đúng

```python
hall = [["."] * 3 for _ in range(2)]
```

Sơ đồ tham chiếu:

```text
hall ──> list ngoài
          ├── [0] ──> [".", ".", "."]
          └── [1] ──> [".", ".", "."]
                       Hai list độc lập
```

Kiểm chứng:

```python
hall = [["."] * 3 for _ in range(2)]
print(hall[0] is hall[1])  # False
hall[0][0] = "X"
print(hall)               # [['X', '.', '.'], ['.', '.', '.']]
```

## 5. Công thức đổi tên ghế thành chỉ số

Với tên ghế đã chuẩn hóa như `C5`:

- Chỉ số hàng: `ord("C") - ord("A") = 2`.
- Chỉ số ghế: `5 - 1 = 4`.

Công thức tổng quát:

```python
row_index = ord(seat_name[0]) - ord("A")
col_index = int(seat_name[1:]) - 1
```

Truy cập ghế bằng `hall[row_index][col_index]`. Chỉ số Python bắt đầu từ 0 nên phải trừ 1 ở số ghế.

## 6. Phân tích độ phức tạp Big-O

Gọi R là số hàng và C là số ghế mỗi hàng.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Đặt ghế | O(1) | Sau khi phân tích tên ghế, truy cập và cập nhật một ô theo chỉ số. |
| Đếm ghế trống | O(R × C) | Phải kiểm tra toàn bộ R × C ô. |
| Tìm khối k ghế | O(R × C) | Trong trường hợp xấu nhất phải duyệt tất cả ghế; mỗi ô chỉ xử lý một lần. |
| Tạo phòng | O(R × C) | Khởi tạo R hàng, mỗi hàng C ghế. |

Bộ nhớ của phòng là O(R × C). Thuật toán tìm khối dùng thêm O(1) bộ nhớ phụ vì chỉ lưu chỉ số hàng, cột và bộ đếm liên tiếp.

## 7. Dữ liệu mẫu và kết quả kiểm tra dự kiến

Phòng mẫu có 5 × 10 = 50 ghế. Sáu ghế được đặt trước: A3, A4, C5, C6, C7, E1. Do đó số ghế trống ban đầu là 50 - 6 = 44.

- Tìm 3 ghế liền nhau: A5 đến A7.
- Tìm 10 ghế liền nhau: B1 đến B10.
- Tìm 11 ghế: không có kết quả vì mỗi hàng chỉ có 10 ghế.
