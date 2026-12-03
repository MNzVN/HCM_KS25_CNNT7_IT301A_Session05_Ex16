"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers.

    Giải pháp 1 (Mô phỏng xoay từng bước trên bản sao):
    - Ý tưởng: Tạo bản sao danh sách, rút gọn số bước bằng phép chia lấy dư (k % n),
      sau đó lặp từng bước lấy phần tử đầu đưa xuống cuối (pop(0) + append).
    - Độ phức tạp: Thời gian O(n * (k % n)) — xấu nhất O(n^2) khi k = n - 1;
      bộ nhớ phụ O(n).
    """
    n = len(drivers)
    if n == 0:
        return []

    steps = k % n
    result = list(drivers)
    for _ in range(steps):
        first_driver = result.pop(0)
        result.append(first_driver)
    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai.

    Giải pháp 2 (Cắt lát / Ánh xạ chỉ số trực tiếp theo phép chia lấy dư):
    - Ý tưởng: Chuẩn hóa độ lệch offset = k % n, sau đó cắt đoạn từ offset tới cuối
      ghép với đoạn từ đầu tới offset (drivers[offset:] + drivers[:offset]).
    - Độ phức tạp: Thời gian O(n) (mỗi phần tử chỉ được chép đúng 1 lần);
      bộ nhớ phụ O(n).
    """
    n = len(drivers)
    if n == 0:
        return []

    offset = k % n
    return drivers[offset:] + drivers[:offset]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn (rotate_v2)."""
    if not drivers:
        return "Chưa có tài xế nào trong hàng."

    rotated = rotate_v2(drivers, k)
    first = rotated[0]
    following = ", ".join(rotated[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {first}, tiếp theo: {following}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])