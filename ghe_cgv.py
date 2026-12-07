"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu."""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Tạo phòng có rows hàng, cols ghế; mỗi hàng là một list riêng."""
    if (type(rows) is not int or type(cols) is not int
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Tạo phòng mẫu 5 x 10 với các ghế đã đặt theo đề."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Trả về chuỗi sơ đồ ghế và màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi tên ghế thành chỉ số hàng, ghế; báo ValueError nếu sai."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")
    seat_name = text.strip().upper()
    if len(seat_name) < 2 or not seat_name[0].isalpha() or not seat_name[0].isascii():
        raise ValueError("Ghế không hợp lệ")
    if not seat_name[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(seat_name[0]) - ord("A")
    seat_number = int(seat_name[1:])
    if not 0 <= row_index < len(hall) or not 1 <= seat_number <= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row_index, seat_number - 1


def book(hall, text):
    """Đặt ghế trống và trả về tên ghế chuẩn."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{seat_index + 1}"
    if hall[row_index][seat_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_index][seat_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy ghế đã đặt và trả về tên ghế chuẩn."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{seat_index + 1}"
    if hall[row_index][seat_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_index][seat_index] = "."
    return seat_name


def free_count(hall):
    """Trả về số ghế trống và tổng số ghế."""
    total = sum(len(row) for row in hall)
    available = sum(seat == "." for row in hall for seat in row)
    return available, total


def find_block(hall, k):
    """Tìm khối k ghế trống liền nhau đầu tiên theo thứ tự hàng và cột."""
    if type(k) is not int or not 1 <= k <= (len(hall[0]) if hall else 0):
        return None

    for row_index, row in enumerate(hall):
        consecutive = 0
        for seat_index, seat in enumerate(row):
            if seat == ".":
                consecutive += 1
                if consecutive == k:
                    start_index = seat_index - k + 1
                    row_name = chr(65 + row_index)
                    return f"{row_name}{start_index + 1}", f"{row_name}{seat_index + 1}"
            else:
                consecutive = 0
    return None
